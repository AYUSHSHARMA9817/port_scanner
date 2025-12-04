# Multi-threaded Port Scanner

A fast, concurrent TCP port scanner written in Python that scans all 65,535 ports on a target host using multi-threading for efficient performance.

## Features

- **Full Port Range Scanning**: Scans all TCP ports (1-65535)
- **Multi-threaded**: Configurable concurrent threads for fast scanning
- **Thread-safe Operations**: Uses locks to prevent race conditions during output
- **Hostname Resolution**: Automatically resolves hostnames to IP addresses
- **Connection Timeout**: 1-second timeout per port for optimal speed
- **Simple CLI Interface**: Easy-to-use command-line prompts

## Requirements

- Python 3.6+
- Standard library only (no external dependencies)

## Installation

Clone the repository:
- ``` git clone https://github.com/yourusername/port-scanner.git ```
- ``` cd port-scanner ```

## Usage

Run the scanner:
- ``` python portscanner.py ```

You'll be prompted to enter:
1. **Target host**: IP address or hostname (e.g., `scanme.nmap.org` or `192.168.1.1`)
2. **Number of threads**: Recommended default is 4000 for optimal performance


## How It Works

The scanner uses Python's `ThreadPoolExecutor` to manage concurrent connections across all ports. Each thread attempts a TCP connection to a specific port:
- **Open ports**: Connection succeeds (result code 0)
- **Closed/filtered ports**: Connection fails or times out

Thread-safe printing ensures clean output even with thousands of concurrent threads.

## Performance

- **Recommended thread count**: 4000 threads
- **Timeout per port**: 1 second
- **Average scan time**: Varies by network and target (typically 1-3 minutes for responsive hosts)

## Legal Disclaimer

⚠️ **WARNING**: Only scan systems you own or have explicit permission to test. Unauthorized port scanning may be illegal in your jurisdiction and violate terms of service.

This tool is intended for:
- Network security auditing
- Penetration testing (with authorization)
- Educational purposes
- System administration

## Limitations

- TCP ports only (no UDP scanning)
- No service/version detection
- No OS fingerprinting
- Basic error handling

## Future Enhancements

- [ ] UDP port scanning support
- [ ] Service version detection
- [ ] Output to file (JSON/CSV)
- [ ] Progress bar
- [ ] Port range customization
- [ ] Stealth scanning modes

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Created by Ayush Sharma.

## Acknowledgments

Built using Python's standard library `socket` and `concurrent.futures` modules.

