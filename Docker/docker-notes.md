## DOCKER NOTES

# MY NOTES FROM THE DOCKER MUDLE IN THE COURSE WILL ALL APPEAR HERE

CONTENTS



WHAT ARE CONTAINERS?
A container packages an application **together with everything it needs to run**
(code, libraries, runtime, settings), so it **runs the same on any machine**.
Each container is isolated and has their own environment for each application.

### Analogy: the lunchbox 🍱
Mum packs a lunchbox with a sandwich, a fork, a drink and a napkin: everything needed to eat lunch.
Wherever it's opened (school, the park, the car), it's the same lunch, with everything needed inside.

| Lunchbox | Docker |
|---|---|
| The sandwich | The app |
| Fork, drink, napkin | Everything the app needs to run (dependencies) |
| The packed lunchbox | The container |
| School, park, car | Any computer |
| Same lunch everywhere | Runs the same everywhere |


## OVERVIEW OF DOCKER 

Docker is an opne platform devolping, shipping and running applications in containers. 
Docker engine: powers everything, a powerful, portable abd lightweight application runtime and packgaing tool.
Docker hub: App store of docker where you can find images. A cloud service for sharing applications and automating workflows. 

### My way to remember it
- **Image** = a screenshot: the complete app and everything it needs, frozen and unchanging (read-only)
- **Container** = pressing play: the same image, now actually running
- One image can be "played" as many containers at once

## IMPORTANCE OF DOCKER IN MODERN DEVELOPMENT AND OPERATIONS
- **Simplified deployment:** build once, run anywhere: laptop, server or cloud
- **Kills "it works on my machine":** everyone runs the same environment (same versions, libraries and settings)
- **Fast and lightweight:** containers start in seconds; they share the host's kernel instead of booting a full OS like a VM
- **Collaboration:**
  - New team members get the full setup in one command (`docker compose up`)
  - The Dockerfile lives in Git, so the setup is documented, reviewable and shared
  - Images are shared through registries (Docker Hub, AWS ECR): push once, everyone pulls the same thing
  - Dev, testing and production all use the **same image**, so what's tested is exactly what goes live
  - Teams can own separate containers (microservices) without breaking each other's work



## Containers vs VMs

| | Virtual machine (VM) | Container |
|---|---|---|
| **Startup time** | Minutes: has to boot a full operating system | Seconds (`docker run` / `docker compose up`) |
| **Operating system** | Each VM runs its own **full guest OS** | **Shares the host's OS kernel**, so no guest OS is needed |
| **Size** | Large: usually **gigabytes** | Small: usually **megabytes** |
| **Resources** | Uses more CPU, RAM and disk | Resource-efficient: many can run on one machine |
| **Isolation** | **Strong**: fully separated at the hardware level | **Process-level**: lighter, but less separated than a VM |
| **Portability** | Less portable: large and tied to the hypervisor | Highly portable: runs the same anywhere Docker runs |
| **Managed by** | A **hypervisor** (e.g. VMware, VirtualBox, the AWS EC2 hypervisor) | A **container engine** (e.g. Docker) |
| **Best for** | Running different operating systems, or when strong security separation is needed | Packaging and shipping apps quickly and consistently |

**Why the difference?** A VM virtualises the **hardware**, so it needs its own full guest OS,
which takes time and resources. A container virtualises the **operating system**, so it shares the host's kernel
and only packages the app and its dependencies.

**Real-world link:** my EC2 instance is a VM. In practice, containers often run *on top of* VMs,
e.g. Docker containers running on an EC2 instance.