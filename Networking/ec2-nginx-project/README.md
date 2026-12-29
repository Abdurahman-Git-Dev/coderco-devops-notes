# Domain + EC2 + NGINX + DNS Project

Part of the Networking module of the CoderCo DevOps course.

## Objective
Buy a domain, deploy NGINX on an AWS EC2 instance, and make the page load over my own domain.

**Result:** `http://abdurahman23.co.uk` serves the NGINX default page from my EC2 instance.

![NGINX on my domain](screenshots/nginx-on-domain.png)

## Architecture
```
Browser
  │  1. DNS lookup: abdurahman23.co.uk → 18.135.96.106 (Cloudflare A record)
  ▼
EC2 public IP 18.135.96.106 (eu-west-2)
  │  2. Security group allows TCP port 80
  ▼
NGINX on Amazon Linux 2023
  │  3. Returns the default web page over HTTP
  ▼
Browser shows "Welcome to nginx!"
```

## What I built

### 1. Domain
- Registered `abdurahman23.co.uk` through **Cloudflare Registrar**
- Cloudflare hosts the domain's DNS

### 2. EC2 instance
| Setting | Value |
|---|---|
| Region | Europe (London) `eu-west-2` |
| AMI | Amazon Linux 2023 |
| Instance type | `t3.micro` |
| Key pair | ED25519, stored in `~/.ssh` with `chmod 400` (never committed) |
| Public IPv4 | `18.135.96.106` |
| Private IPv4 | `172.31.21.198` |

### 3. Security group (firewall)
| Direction | Port | Protocol | Source | Why |
|---|---|---|---|---|
| Inbound | 80 | TCP | `0.0.0.0/0` | Anyone can load the web page |
| Inbound | 22 | TCP | `<my-home-ip>/32` | Only I can SSH in |
| Outbound | All | All | `0.0.0.0/0` | Server can download packages |

### 4. DNS record (Cloudflare)
| Type | Name | Content | Proxy | TTL |
|---|---|---|---|---|
| A | `@` | `18.135.96.106` | DNS only | Auto |

## Commands used

**On my Mac**
```bash
curl -4 ifconfig.me                                   # find my public IPv4 for the SSH rule
mv ~/Downloads/coderco-nginx.pem ~/.ssh/              # move the key out of Downloads
chmod 400 ~/.ssh/coderco-nginx.pem                    # owner read-only, required by SSH
ssh -i ~/.ssh/coderco-nginx.pem ec2-user@18.135.96.106
```

**On the EC2 instance**
```bash
sudo yum install -y nginx        # install NGINX
sudo systemctl enable nginx      # start on every boot
sudo systemctl start nginx       # start now
sudo systemctl status nginx      # check: active (running)
curl localhost                   # test from inside the server
nslookup abdurahman23.co.uk      # check the A record resolves
```

## What I learnt
- **DNS in practice:** an A record maps a domain name to an IPv4 address. `nslookup` confirmed the domain resolves to my EC2 IP
- **Public vs private IP:** the instance has a private IP in the VPC (`172.31.21.198`) and a public IP (`18.135.96.106`). AWS maps one to the other: static NAT
- **VPC DNS resolver:** inside AWS, DNS queries go to `172.31.0.2`, the VPC's built-in resolver (network address + 2)
- **CIDR in practice:** `/32` = exactly one address (my SSH rule), `0.0.0.0/0` = every address (the HTTP rule)
- **Ports and the OSI model:** HTTP runs on TCP port 80 (layer 4 → layer 7). The security group is a firewall deciding which ports are reachable
- **Least privilege:** open only what's needed. Port 80 to everyone, SSH only to my IP, no HTTPS port since nothing listens on it
- **Services with systemd:** `enable` (start on boot) vs `start` (start now)

## Challenges and how I solved them
- **"My IP" picked my IPv6 address.** The SSH rule auto-filled an IPv6 address, but the instance only has a public IPv4, so SSH would have been blocked. I found my IPv4 with `curl -4 ifconfig.me` and added it as a custom `/32` rule.
- **Cloudflare's proxy.** Cloudflare proxies new records by default (orange cloud). My server has no HTTPS, so I set the record to **DNS only**, so the domain points straight at the EC2 IP.
- **zsh vs bash quoting.** Earlier, an unquoted `*` in a command failed in zsh with `no matches found`. Quoting the pattern fixed it.

## Next steps
- Add **HTTPS** with a free Let's Encrypt certificate (Certbot) and open port 443
- Attach an **Elastic IP**, so the public IP doesn't change if the instance restarts
- Replace the default page with my own HTML
- Recreate the whole setup with **Terraform** (Infrastructure as Code)

> Note: the EC2 instance has been terminated to avoid ongoing costs. The screenshots show the project running.s