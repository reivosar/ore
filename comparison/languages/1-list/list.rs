use std::{fs, io};

fn main() -> io::Result<()> {
    let mut names = Vec::new();
    for entry in fs::read_dir(".")? {
        let entry = entry?;
        let info = entry.metadata()?;
        if info.is_file() && info.len() > 1_000_000 {
            names.push(entry.file_name().to_string_lossy().into_owned());
        }
    }
    names.sort();
    for name in names {
        println!("{name}");
    }
    Ok(())
}
