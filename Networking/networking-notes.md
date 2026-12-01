# Networking Notes

My notes from the Networking module of the CoderCo DevOps course.

## Contents
- [Introduction to computer networks](#introduction-to-computer-networks)
- [Key networking components](#key-networking-components)
- [IP and MAC addresses](#ip-and-mac-addresses)
- [Ports and protocols](#ports-and-protocols)
- [TCP vs UDP](#tcp-vs-udp)
- [OSI model](#osi-model)
- [TCP/IP model](#tcpip-model)
- [DNS](#dns)
- [/etc/hosts](#etchosts)
- [Routing](#routing)
- [Subnetting and CIDR](#subnetting-and-cidr)
- [Binary and IP addresses](#binary-and-ip-addresses)
- [Subnet calculations](#subnet-calculations)
- [NAT](#nat)
- [Network troubleshooting](#network-troubleshooting)
- [Cloud-native networking](#cloud-native-networking)

---

## Introduction to computer networks
- **Definition:** connecting devices so they can share information
- **Purpose:** communication and resource sharing

| Type | Meaning | Example |
|---|---|---|
| **LAN** (Local Area Network) | Connects devices over a small area | Your home network: router, laptop, TV, printer |
| **WAN** (Wide Area Network) | Connects devices over a large area | A company linking its New York and London offices to share documents |

### Why networking matters in modern infrastructure
- **Foundation:** enables communication between devices
- **Resource sharing:** files, printers and more
- **Internet:** critical for browsing, streaming and communication
- **Applications:** the backbone for app connectivity and data transfer
- **Servers:** enables communication between servers
- **Deployment:** critical for launching and updating apps
- **Management:** crucial for monitoring and managing infrastructure
- **Optimisation:** improves troubleshooting, performance and scalability

## Key networking components

| Component | Job |
|---|---|
| **Switch** | Connects devices within the same network (LAN) and manages data flow inside it |
| **Router** | Directs traffic between different networks |
| **Firewall** | Protects a network from unauthorised access |

## IP and MAC addresses

### IP address
A unique identifier for a device on a network, so devices can find and talk to each other.

| | IPv4 | IPv6 |
|---|---|---|
| Size | 32-bit | 128-bit |
| Format | 4 decimal numbers separated by dots | 8 groups of 4 hex digits separated by colons |
| Example | `192.168.1.10` | `2001:0db8:0000:0000:0000:ff00:0042:8329` |

Moving from IPv4 to IPv6 is essential for the internet to keep growing, because we're running out of IPv4 addresses.

### MAC address
- **Media Access Control** address: a unique identifier given to a network interface (network card)
- **Format:** 48-bit, written in hexadecimal (0–9, A–F), e.g. `00:1A:2B:3C:4D:5E`
- Works at the **data link layer (layer 2)**
- Identifies devices **within a local network**
- Essential for network communication and security

**IP vs MAC:** the IP address gets data to the right network and device across networks; the MAC address delivers it to the right device on the local network.

## Ports and protocols

**Port:** a virtual point where network connections start and end, so traffic reaches the right application. For example, websites use **port 80** (HTTP) or **443** (HTTPS), while email uses different ports.

**Protocol:** a set of rules devices follow to communicate. Like human languages, protocols let devices understand each other, whatever their hardware or operating system.

| Port | Protocol |
|---|---|
| 22 | SSH |
| 53 | DNS |
| 80 | HTTP |
| 443 | HTTPS |

## TCP vs UDP

| TCP | UDP |
|---|---|
| Connection-oriented: sets up a connection with a **handshake** first | Connectionless: no setup, just sends |
| Reliable: guarantees delivery and correct order | Less reliable: no guarantee of delivery or order |
| Slower, because of the connection setup and checks | Faster, because there's no handshake |
| Error checking, resends lost data, flow control | No resending or flow control |
| Used for: web browsing, email, file downloads | Used for: video calls, live streaming, online gaming, DNS, many VPNs |

- **TCP** is like the postman with recorded delivery: every piece is numbered, checked and resent if lost.
- **UDP** is like shouting across the room: fast, but some words can get lost. Fine for real-time apps, where a resend would arrive too late anyway.

## OSI model

A **communication model** splits networking into layers, so each part can do its job, be swapped or be improved without breaking the others.

| # | Layer | What it does | Examples | Data unit |
|---|---|---|---|---|
| 7 | Application | What the user's apps talk through | HTTP, HTTPS, FTP, SSH, DNS, SMTP | Data |
| 6 | Presentation | Translates, encrypts and compresses data | TLS/SSL, JPEG, encoding | Data |
| 5 | Session | Opens, keeps alive and closes sessions between devices | APIs, sockets | Data |
| 4 | Transport | End-to-end delivery to the right app, using ports | TCP, UDP | Segments |
| 3 | Network | Moves data between networks using IP addresses | IP, ICMP, routers | Packets |
| 2 | Data link | Moves data between devices on the same network using MAC addresses | Ethernet, switches | Frames |
| 1 | Physical | The raw signals: cables, Wi-Fi, electricity | Cables, Wi-Fi, hubs | Bits |

**Remember the order (bottom up):** **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way

## TCP/IP model

The model the internet actually uses, a simplified 4-layer version of OSI:

| TCP/IP layer | Matches OSI layers | Examples |
|---|---|---|
| Application | 7, 6, 5 | HTTP, TLS, DNS |
| Transport | 4 | TCP, UDP |
| Internet | 3 | IP |
| Network access | 2, 1 | Ethernet, Wi-Fi |

## DNS

### What is DNS?
- The **Domain Name System**: the internet's phonebook
- Translates domain names (like `google.com`) into IP addresses
- Makes the internet easy to use, because we search by name instead of remembering numbers

### DNS components
- **Name servers:** store DNS records and answer queries
  - **Authoritative:** holds the official records for a domain
  - **Recursive (resolver):** goes and finds the answer for you
- **Zone files:** store a domain's DNS records in a readable, manageable format
- Find a domain's name servers with: `dig ns google.com`

### DNS records
A record is an entry in a zone file. Each has a name, TTL (time to live), class, type and data.

| Record | What it does |
|---|---|
| **A** | Maps a domain name to an IPv4 address |
| **AAAA** | Maps a domain name to an IPv6 address |
| **CNAME** | An alias: points one name to another name (e.g. `www.example.com` → `example.com`) |
| **MX** | The mail server that receives email for the domain |
| **TXT** | Any text, commonly used for domain verification and SPF (email security) |
| **NS** | The name servers for the domain |

### How DNS resolution works
Typing `google.com` into your browser:
1. Your computer checks its **local cache** (and `/etc/hosts`)
2. If it doesn't know, it asks a **DNS resolver** (usually your router or internet provider)
3. The resolver checks its own cache
4. If not cached, it asks a **root server**. The