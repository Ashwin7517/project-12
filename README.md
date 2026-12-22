# project-12: System Utilities

Inspect disk usage, processes, and environment configuration.

Three complete, standalone Python 3 applications. Standard library only — no dependencies to install.

| Application | What it does | Run |
| --- | --- | --- |
| [disk_usage_report](disk_usage_report/) | Show human-readable disk capacity and usage for one or more filesystem paths. | `cd disk_usage_report && python3 disk_usage_report.py --help` |
| [process_list](process_list/) | List running processes from /proc with PID, name, and state, sorted by memory or PID. | `cd process_list && python3 process_list.py --help` |
| [env_config_loader](env_config_loader/) | Load environment-style configuration files with variable interpolation and typed getters. | `cd env_config_loader && python3 env_config_loader.py --help` |

## Test everything in this repo

```sh
for d in */; do (cd "$d" && python3 -m unittest discover -p 'test_*.py'); done
```
