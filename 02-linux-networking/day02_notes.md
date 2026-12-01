# Day 2 - Linux and Networking Fundamentals
**Date:** 1 December 2026

## Linux commands learned
Learnt the basics of navigating through a Linux environment using WSL 2 and Ubuntu.

- `pwd` - Display the current working directory.
- `cd` - Navigate between directories.
- `ls` - List files and directories.
- `mkdir` - Create directories.
- `touch` - Create files.
- `echo` - Display text and redirect output into files.
- `cat` - Display file contents.
- `grep` - Search and filter text.
- `cp` - Copy files.
- `mv` - Move or rename files.
- `chmod` - Modify file permissions.
- `clear` - Clear the terminal.

## File permissions
Learnt the numerical and symbolic representations of Linux file permissions.

- Read (r) = 4
- Write (w) = 2
- Execute (x) = 1
- No permission = 0

Practised changing permissions using `chmod` and understood the importance of the principle of least privilege in cybersecurity.

## Networking concepts
Recapped the networking fundamentals I learnt at university by analysing my laptop's network configuration through Ubuntu.

Covered the following concepts:

- IPv4 and IPv6 addresses.
- MAC addresses.
- Private and public IP addresses.
- Localhost and loopback interfaces.
- Default gateways and routing.
- Network ports and sockets.
- TCP, UDP and the TCP three-way handshake.
- DNS and its different record types.
- HTTP, HTTPS and HTTP status codes.

## Networking commands learned

- `ip addr` - Display network interfaces and IP addresses.
- `ip route` - Display the routing table and default gateway.
- `ping -c` - Test connectivity using a specified number of requests.
- `ss -tuln` - Display listening TCP and UDP sockets.
- `getent hosts` - Resolve hostname information.
- `getent ahostsv4` - Resolve IPv4 address information.
- `curl -I` - Retrieve HTTP response headers.

## Practical exercises completed

- Created a Linux practice environment using Ubuntu.
- Created and populated a simulated authentication log.
- Filtered and counted successful and failed login attempts using `grep`.
- Created backups and renamed files.
- Changed and verified file permissions.
- Completed an independent Linux practical assessment.
- Analysed my local network interfaces and routing table.
- Tested localhost connectivity with zero packet loss.
- Inspected listening TCP and UDP sockets.
- Performed DNS lookups and HTTPS requests.
- Completed an independent networking practical assessment.

## Mistakes and lessons learned

- Struggled initially with dictionary structures during the Python retention assessment.
- Confused relative and absolute file paths when navigating Linux directories.
- Learnt that `grep` waits for standard input when no filename is provided.
- Made mistakes converting symbolic permissions into numerical permissions.
- Forgot some command flags during the networking assessment.
- Learnt that DNS lookup commands require a hostname rather than a complete URL.
- Understood the importance of explicitly specifying HTTPS when making secure web requests.

## Reflection

Today's session helped me become more comfortable using Linux and reinforced my existing networking knowledge. I was able to correct several mistakes independently through troubleshooting.

Moving forward, I need to improve my understanding of file paths, numerical permissions, command flags and Python data structures.

These fundamentals will support my future cybersecurity, machine learning and application deployment projects.

All security log data used during this session was simulated, and practical network diagnostics were limited to my own environment and the designated example domain.