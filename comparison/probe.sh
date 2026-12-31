# usage: probe.sh label base_url ; prints status codes per check
u=$2; H='content-type: application/json'
for i in $(seq 100); do curl -s -o /dev/null -m 1 $u && break; sleep 0.2; done
c() { curl -s -m 5 -o /dev/null -w '%{http_code}' -H "$H" "$@"; }
new=$(curl -s -m 5 -w '\n%{http_code}' -H "$H" -d '{"text":"milk","done":false}' $u); id=$(echo "$new" | sed '$d' | jq -r .id)
echo "$1: create=$(echo "$new" | tail -1) list=$(c $u) get=$(c $u/$id) patch=$(c -X PATCH -d '{"done":true}' $u/$id) patched=$(curl -s $u/$id | jq -c .done) | wrongtype=$(c -d '{"text":1}' $u) missing=$(c -d '{}' $u) broken=$(c -d 'broken' $u) unknown=$(c -d '{"text":"a","x":1}' $u) badpatch=$(c -X PATCH -d '{"done":"yes"}' $u/$id) | default=$(curl -s -H "$H" -d '{"text":"b"}' $u | jq -c .done) rows=$(curl -s $u | jq length)"
id2=$(curl -s -H "$H" -d '{"text":"c","done":false}' $u | jq -r .id); echo "   finish=$(c -X POST $u/$id2/finish) finished=$(curl -s $u/$id2 | jq -c .done) delete=$(c -X DELETE $u/$id) gone=$(c $u/$id)"
