#!/bin/sh
# The real databases for the cases with --- servers.
#
#   brew install postgresql@17 mysql@8.4, and brew install --skip-post-install --skip-link mariadb@11.4. Then MARIADB says where it is
#   export $(tests/servers.sh start FOLDER)      they keep all they have in this new folder, and listen only to this computer
#   ./make.sh                                    or bin/ore --check bin/ore 36-servers.case
#   tests/servers.sh stop FOLDER                 the folder can go after that
#
# Nothing in them has to outlive a power failure, so they do not wait for the disk.
# It writes what the cases have to know: SERVERS and SERVERS_CA. Programs that stand elsewhere are found with
# POSTGRES, MYSQL, and MARIADB, the folder of each that has bin in it.
set -e
if [ $# != 2 ]; then
  echo "write tests/servers.sh start FOLDER, or stop FOLDER" >&2
  exit 2
fi

if [ "$1" = stop ]; then
  for f in "$2"/*.pid "$2/postgres/postmaster.pid"; do
    [ -f "$f" ] || continue
    id=$(head -1 "$f")
    # only what was started with this folder
    case $(ps -o command= -p "$id") in *"$2"*) kill "$id" ;; esac
  done
  exit 0
fi

[ ! -e "$2" ] || { echo "$2 is there already" >&2; exit 2; }
mkdir -p "$2"
cd "$2"
here=$(pwd)
brew=$(brew --prefix 2> /dev/null || echo /opt/homebrew)
postgres=${POSTGRES:-$brew/opt/postgresql@17}
mysql=${MYSQL:-$brew/opt/mysql@8.4}
mariadb=${MARIADB:-$brew/opt/mariadb@11.4}
password=pear-Secret1-longer-than-any-salt
p=5501 m=5502 a=5503
# when one of them does not start, this says why
trap '[ $? = 0 ] || tail -n 30 "$here"/*.log >&2' EXIT
# each has its own place for what is there only for a while, because they clear it away when they start
mkdir mysql.tmp mariadb.tmp

# an authority of our own, and a certificate for localhost
{
  openssl req -x509 -newkey rsa:2048 -nodes -days 30 -subj "/CN=ore tests" -keyout ca.key -out ca.pem
  openssl req -newkey rsa:2048 -nodes -subj "/CN=localhost" -keyout server.key -out server.csr
  printf 'subjectAltName=DNS:localhost,IP:0:0:0:0:0:0:0:1\nextendedKeyUsage=serverAuth\n' > names
  openssl x509 -req -in server.csr -CA ca.pem -CAkey ca.key -CAcreateserial -days 30 -extfile names -out server.pem
} 2> certificates.log
chmod 600 server.key

echo "$password" > password
"$postgres/bin/initdb" -D "$here/postgres" -U root --pwfile=password --auth=scram-sha-256 --locale=C --encoding=UTF8 > postgres.log
# who belongs to one of these two is asked for the password in the old ways
printf 'host all +asked_md5 localhost md5\nhost all +asked_plainly localhost password\n' | cat - postgres/pg_hba.conf > hba
cp hba postgres/pg_hba.conf
"$postgres/bin/pg_ctl" -D "$here/postgres" -l "$here/postgres.log" -w start -o "-p $p -c listen_addresses=localhost -c unix_socket_directories= -c max_connections=500 -c fsync=off -c ssl=on -c ssl_cert_file='$here/server.pem' -c ssl_key_file='$here/server.key'" > /dev/null
PGPASSWORD=$password "$postgres/bin/psql" -h localhost -p $p -U root -d postgres -q -c "create role asked_md5; create role asked_plainly"

cat > first.sql <<SQL
create user if not exists 'root'@'%' identified by '$password';
grant all on *.* to 'root'@'%' with grant option;
alter user 'root'@'localhost' identified by '$password';
drop user if exists ''@'localhost';
SQL
# name, program, port, and what only this one knows
start() {
  name=$1 program=$2 port=$3
  shift 3
  nohup "$program" --no-defaults --datadir="$here/$name" --tmpdir="$here/$name.tmp" --port="$port" --bind-address=127.0.0.1 --socket="$here/$name.sock" --pid-file="$here/$name.pid" \
    --init-file="$here/first.sql" --max-connections=500 --max-allowed-packet=64M --skip-log-bin --innodb-doublewrite=0 --innodb-flush-log-at-trx-commit=0 --innodb-flush-method=nosync --ssl-ca="$here/ca.pem" --ssl-cert="$here/server.pem" --ssl-key="$here/server.key" "$@" > "$name.log" 2>&1 < /dev/null &
}
"$mysql/bin/mysqld" --no-defaults --initialize-insecure --basedir="$mysql" --datadir="$here/mysql" --tmpdir="$here/mysql.tmp" > mysql.log 2>&1
start mysql "$mysql/bin/mysqld" $m --basedir="$mysql" --mysqlx=OFF
"$mariadb/bin/mariadb-install-db" --no-defaults --auth-root-authentication-method=normal --basedir="$mariadb" --datadir="$here/mariadb" --tmpdir="$here/mariadb.tmp" > mariadb.log 2>&1
start mariadb "$mariadb/bin/mariadbd" $a --basedir="$mariadb" --debug-no-sync --skip-sync-frm

for name in mysql mariadb; do
  n=0
  until grep -q "ready for connections" $name.log; do
    n=$((n + 1))
    [ $n -lt 300 ] || { echo "$name does not start" >&2; exit 1; }
    sleep 0.2
  done
done
echo "SERVERS=postgres:$p,mysql:$m,mariadb:$a"
echo "SERVERS_CA=$here/ca.pem"
