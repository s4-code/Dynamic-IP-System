# Dynamic IP Connection System

**A Python Client-Server Networking Experiment**

## Overview

This project demonstrates a dynamic endpoint discovery mechanism using Python sockets and HTTP requests.

The main idea is to separate connection information from the client source code.

Instead of relying on a hardcoded IP address, the client retrieves connection information from an externally hosted text file.

This demonstrates how a client can discover an updated network endpoint without requiring changes to its original source code.

## Project Architecture

The project consists of two main components:

### 1. Client (`client.py`)

The client is responsible for:

- Retrieving connection information from an HTTP resource.
- Extracting the IP address and port.
- Establishing a TCP connection.
- Receiving data from the server.
- Returning command output in the current implementation.

### 2. Server (`server.py`)

The server is responsible for:

- Creating a TCP socket.
- Binding to a specified IP address and port.
- Listening for incoming connections.
- Accepting client connections.
- Sending data through the established socket.
- Receiving responses.

## Dynamic IP Discovery

One of the interesting concepts in this project is dynamic endpoint discovery.

### Traditional approach

In a traditional client-server application, the client might contain a predefined endpoint:

```python
ip = "192.168.1.100"
port = 5000
```

If the server's public IP changes, the client configuration becomes outdated.

### Dynamic approach

This project explores a different concept:

1. Store the current endpoint in an externally accessible text resource.
2. Let the client retrieve that resource.
3. Extract the connection information.
4. Use the retrieved information to identify the server endpoint.

The important concept is that the connection configuration is independent of the client source code.

### Why is this useful?

- Avoids hardcoding network configuration.
- Demonstrates endpoint discovery.
- Helps understand dynamic network environments.
- Separates application logic from connection configuration.
- Provides an educational example of HTTP and TCP working together.

**Important:** Updating an endpoint does not preserve an existing TCP connection. If the connection is interrupted, a new connection must be established.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Socket | TCP communication |
| Requests | HTTP resource retrieval |
| Subprocess | Process execution in the current implementation |
| TCP | Reliable transport communication |

## Project Structure

```text
Dynamic-IP-System/
│
├── client.py
├── server.py
└── README.md
```

## Networking Concepts

This project introduces several networking concepts:

**TCP Communication**

TCP provides a connection-oriented communication mechanism between two endpoints.

**HTTP Requests**

HTTP allows an application to retrieve configuration information from an external resource.

**Dynamic Endpoint Discovery**

A client can obtain updated connection information from an external configuration source.

**Client-Server Architecture**

The client initiates communication while the server listens for incoming connections.

## Current Limitations

The current implementation is experimental and has several limitations:

- No authentication mechanism.
- No encryption layer.
- No secure command authorization.
- Limited connection recovery.
- No structured communication protocol.
- No robust error handling.
- No protection against unauthorized access.
- No proper handling of simultaneous clients.

The current client also needs corrections to its IP and port variable handling and reconnection logic.

## Security Considerations

The current implementation uses shell command execution through Python's `subprocess` module.

Allowing remote input to reach a shell can expose a computer to serious security risks.

For this reason, this project should only be studied in an isolated environment with systems that you own or have explicit authorization to test.

A production-grade remote administration system should implement:

- Mutual authentication.
- Encrypted communication using TLS.
- Strict command authorization.
- Restricted operations.
- Secure session management.
- Logging and auditing.
- Protection against replay attacks.

## Educational Purpose

This project explores the relationship between HTTP-based configuration discovery and TCP client-server communication.

Its primary educational value is understanding how network endpoints can be discovered dynamically and how different communication protocols can work together.

**Disclaimer:** This project is intended for educational networking experiments and authorized environments only.
