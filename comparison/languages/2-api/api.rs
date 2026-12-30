use std::{fs, io};
use tiny_http::{Response, Server};

fn big() -> io::Result<Vec<String>> {
    let mut names = Vec::new();
    for entry in fs::read_dir(".")? {
        let entry = entry?;
        let info = entry.metadata()?;
        if info.is_file() && info.len() > 1_000_000 {
            names.push(entry.file_name().to_string_lossy().into_owned());
        }
    }
    names.sort();
    Ok(names)
}

fn main() {
    let server = Server::http("127.0.0.1:8103").unwrap();
    for request in server.incoming_requests() {
        let response = if request.url() != "/big" {
            Response::from_string("not found").with_status_code(404)
        } else {
            match big() {
                Ok(names) => Response::from_string(names.join("\n")),
                Err(_) => Response::from_string("server error").with_status_code(500),
            }
        };
        let _ = request.respond(response);
    }
}
