# Security

The program is a single-user application. It listens only on `127.0.0.1`, checks the `Host` and `Origin`
headers, accepts only JSON POST requests and sends a content security policy. It has no authentication:
other programs or users on the same computer can reach the local port, so do not expose it to a network.

The only outgoing requests are the optional Chess.com public profile import (no password) and links you open yourself.
There are no passwords, keys or tokens in the project. Profile backup files contain your profile data; share them with care.

To report a problem, open a GitHub issue without including personal data.
