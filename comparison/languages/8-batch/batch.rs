use std::time::Duration;
use std::{fs, io, thread};

const DAY: Duration = Duration::from_secs(24 * 60 * 60);

fn delete_old() -> io::Result<()> {
    for entry in fs::read_dir(".")? {
        let entry = entry?;
        let info = entry.metadata()?;
        let age = info.modified()?.elapsed().unwrap_or_default();
        if info.is_file() && age > DAY * 30 {
            fs::remove_file(entry.path())?;
        }
    }
    Ok(())
}

fn main() {
    loop {
        if let Err(error) = delete_old() {
            eprintln!("{error}");
        }
        thread::sleep(DAY);
    }
}
