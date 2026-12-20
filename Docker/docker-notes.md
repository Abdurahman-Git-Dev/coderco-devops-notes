## DOCKER NOTES

# MY NOTES FROM THE DOCKER MUDLE IN THE COURSE WILL ALL APPEAR HERE

CONTENTS



WHAT ARE CONTAINERS?
- A container packages an application **together with everything it needs to run**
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


## Checking Docker is installed

Once Docker is installed, check it's up and running with these commands:

| Command | What it does |
|---|---|
| `docker --version` | Shows the installed Docker version |
| `docker info` | Shows details about the Docker engine (containers, images, settings) |
| `docker run hello-world` | Pulls a test image and runs it, confirming Docker works |
| `docker ps -a` | Lists **all** containers, including stopped ones |
| `docker images` | Lists the images saved on my machine |

---

## Understanding the Dockerfile

A **Dockerfile** is a set of instructions for building a Docker **image**. The image is then used to create containers.

| Instruction | What it does |
|---|---|
| `FROM` | Sets the **base image** to start from (e.g. `python:3.12-slim`) |
| `WORKDIR` | Sets the **working directory** inside the image for the instructions that follow |
| `COPY` | Copies files **from my machine** into the image |
| `RUN` | Runs a command **while building** the image (e.g. `pip install flask`) |
| `EXPOSE` | Documents which **port** the app listens on |
| `CMD` | The command that runs **when the container starts** |

### Example: my Flask app

```dockerfile
FROM python:3.15-slim
WORKDIR /app
COPY . .
RUN pip install flask
EXPOSE 5002
CMD ["python", "app.py"]
```

### Build and run it

```bash
docker build -t hello-flask .            # build the image (the . means "use this folder")
docker run -d -p 5002:5002 hello-flask   # run it in the background, mapping port 5002
docker ps                                # check it's running
docker stop <container-id>               # stop it
```

> **RUN vs CMD:** `RUN` happens once, when the image is **built**. `CMD` happens every time a container **starts**.

---

## Docker networking

| Network | What it means |
|---|---|
| **Bridge** | The **default**. Containers get their own private network and can talk to each other. Use `-p` to open a port to my machine |
| **Host** | The container **shares my machine's network** directly, so no `-p` port mapping is needed |
| **None** | **No network at all**: the container is fully cut off |

## Linking conatainers together

**Goal:** get a Flask app container to talk to a MySQL database container.

### How it works
Containers on the same **custom network** can find each other **by name**. Docker has a built-in **DNS**, so when Flask asks for `mydb`, Docker turns that name into the MySQL container's IP.

```
my-custom-network
├── mydb   (MySQL)
└── myapp  (Flask) → connects to host="mydb"
```

### Steps

```bash
# 1. Create a custom network
docker network create my-custom-network

# 2. Run MySQL on the network (the name must match host= in app.py)
docker run -d --name mydb --network my-custom-network -e MYSQL_ROOT_PASSWORD=<your-password> mysql:8

# 3. Build the Flask image
docker build -t hello.flask.mysql .

# 4. Run Flask on the same network
docker run -d --name myapp --network my-custom-network -p 5002:5002 -e MYSQL_PASSWORD=<your-password> hello.flask.mysql

# 5. Check both are running
docker ps
```

Then open `http://localhost:5002`. It showed: *"Hello, World! MySQL version: 8.4.13"*, which proves the two containers are talking ✅

### Dockerfile

```dockerfile
FROM python:3.12-slim
RUN apt-get update && apt-get install -y gcc pkg-config default-libmysqlclient-dev && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY . .
RUN pip install flask mysqlclient
EXPOSE 5002
CMD ["python", "app.py"]
```

- `mysqlclient` is partly written in **C**, so it needs **build tools** (`gcc` etc.) that the `slim` image doesn't include
- The pip package is `mysqlclient`, but in Python you `import MySQLdb`

### Key flags

| Flag | Meaning |
|---|---|
| `-d` | Detached: run in the background |
| `--name` | Give the container a name (used for DNS on the network) |
| `--network` | Which network to join |
| `-p 5002:5002` | Map my machine's port → the container's port |
| `-e` | Set an **environment variable** (e.g. passwords) |

### Debugging lessons
- **"Unable to find image locally"**: the image wasn't built, or the name doesn't match → run `docker images` to check
- **Container missing from `docker ps`**: it crashed → run **`docker logs <name>`** to see why (mine was a missing `)`)
- **"Name already in use"**: remove the old container first with `docker rm <name>`
- **`mysql:5.7` fails on Apple-chip Macs**: it has no ARM version, so use `mysql:8`
- **Layer caching**: unchanged steps show `CACHED`, so rebuilds are much faster

### Security
I never hardcode passwords. `app.py` reads the password from an **environment variable** (`os.environ.get("MYSQL_PASSWORD")`), passed in with `-e` when the container runs.



## Docker Compose

**Docker Compose** lets you define and run **multiple containers together** using **one file** and **one command**. It **automatically creates a network** for them, so they can reach each other by service name.

👶 Instead of typing a long `docker run` command for every container, you write them all down once in a file and start everything together.

### Key features

| Feature | What it means |
|---|---|
| **`compose.yaml` file** | One YAML file that describes all the containers (services), ports, networks and environment variables |
| **Simple commands** | Start or stop the whole app with one command |
| **Automatic networking** | Compose creates a network, and services find each other **by name** (no `docker network create` needed) |

### Example: my Flask + MySQL app

```yaml
services:
  mydb:
    image: mysql:8
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_PASSWORD}

  myapp:
    build: .
    ports:
      - "5002:5002"
    environment:
      MYSQL_PASSWORD: ${MYSQL_PASSWORD}
    depends_on:
      - mydb
```

- `build: .` → build the image from the Dockerfile in this folder
- `depends_on` → start `mydb` **before** `myapp`
- `${MYSQL_PASSWORD}` → read from a `.env` file (which is in `.gitignore`, so it's never pushed)

> This one file replaces: `docker network create` + 2× `docker run` + `docker build` 🙌

### Commands

| Command | What it does |
|---|---|
| `docker compose up -d` | Build (if needed) and start everything in the background |
| `docker compose ps` | List the running services |
| `docker compose logs` | Show the logs from all services |
| `docker compose down` | Stop and remove the containers **and** the network |

### Why it matters
- **Makes development and testing easier**: the whole app starts with one command
- **Ensures consistency**: everyone runs the exact same setup from the same file
- **Enhances teamwork**: the `compose.yaml` lives in Git, so the whole team shares it

## Docker registries

A **Docker registry** is where images are **stored and shared** when they're not on your machine. Think of it as an **app store for Docker images** 🏪.

### Key features
| Type | Meaning | Example |
|---|---|---|
| **Public registry** | Anyone can pull the images | Docker Hub |
| **Private registry** | Only people with permission can pull | Amazon ECR |

### Why registries matter in DevOps
- **Streamline deployment**: servers **pull** a ready-made image instead of building it
- **Enhance collaboration**: the whole team pulls the exact same image
- **Ensure consistency**: the same image runs in dev, test and production
- **Fit into CI/CD**: pipelines build the image, push it to a registry, then deploy it

> Workflow: **build → tag → push → pull → run**

---

### Docker Hub (public)
**Docker Hub** is the most popular public registry. When you run `docker pull nginx`, it comes from here.

```bash
docker login                                   # log in (use a Personal Access Token, not your password)
docker build -t <username>/flask-mysql:v1 .    # build and name the image
docker push <username>/flask-mysql:v1          # upload it
docker pull <username>/flask-mysql:v1          # download it anywhere
```

- Image name format: `username/repo-name:tag` (like a delivery address )
- Repo names must be **lowercase**, with no spaces

---

### Keeping secrets out of images: `.dockerignore`
`COPY . .` copies **everything** in the folder into the image, **including `.env`** . A public image would then leak the password.

`.dockerignore` (same folder as the Dockerfile):
```
.env
```

| File | Protects |
|---|---|
| `.gitignore` | What goes to **GitHub** |
| `.dockerignore` | What goes into the **image** (and so onto a registry) |

---

### Amazon ECR (private)
**Amazon ECR** (Elastic Container Registry) is AWS's private registry. Access is controlled by **IAM**, and images sit close to AWS servers (EC2, ECS, EKS).

**Setup:**
1. Install the AWS CLI → check with `aws --version`
2. Log in: `aws login` (pick region `eu-west-2`, then sign in through the browser)
3. Create a **private repository** in the console (ECR → Create repository)

**Push commands** (AWS gives you these under **"View push commands"**):
```bash
# 1. Log Docker into ECR (the token lasts 12 hours)
aws ecr get-login-password --region eu-west-2 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.eu-west-2.amazonaws.com

# 2. Build
docker build -t flask-mysql .

# 3. Tag with the ECR address
docker tag flask-mysql:latest <account-id>.dkr.ecr.eu-west-2.amazonaws.com/flask-mysql:latest

# 4. Push
docker push <account-id>.dkr.ecr.eu-west-2.amazonaws.com/flask-mysql:latest
```

| | Docker Hub | Amazon ECR |
|---|---|---|
| Owner | Docker | AWS |
| Default | Public | **Private**  |
| Log in with | Docker username/token | AWS credentials |
| Best for | Sharing publicly | Apps running on AWS |

---

### Running the image from ECR (pull, don't build)
```bash
docker network create my-app-network

docker run -d --name db --network my-app-network -e MYSQL_ROOT_PASSWORD=<password> mysql:8

docker run -p 5002:5002 --network my-app-network -e MYSQL_PASSWORD=<password> <account-id>.dkr.ecr.eu-west-2.amazonaws.com/flask-mysql:latest
```
Then open `localhost:5002` → *"Hello, World! MySQL version: 8.x"* 

**Same thing with Compose:** swap `build: .` for `image:`
```yaml
services:
  web:
    image: <account-id>.dkr.ecr.eu-west-2.amazonaws.com/flask-mysql:latest
    ports:
      - "5002:5002"
    environment:
      MYSQL_PASSWORD: ${MYSQL_PASSWORD}
    depends_on:
      - db

  db:
    image: mysql:8
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_PASSWORD}
```
- `build: .` = make the image here from the Dockerfile
- `image:` = pull the finished image from a registry (how real servers deploy )

---

### How it all connects
| Piece | Job |
|---|---|
| `app.py` | The code: asks MySQL for its version |
| Image | `app.py` + Python + Flask packed together  |
| Container | The image **running** |
| `db` container | MySQL, the database 🗄️ |
| `my-app-network` | Private network where containers find each other **by name** (Docker DNS) |
| `-p 5002:5002` | The door from my Mac into the app container 🚪 |

> The container **name** (`db`) must match `host=` in `app.py`, and the `depends_on` / service name in Compose.

---

### Debugging lessons
- **`No such image`** → the image wasn't built yet, or the name doesn't match exactly
- **`docker push ...:v1.`** → a trailing dot breaks the tag (the `.` only goes on `docker build`)
- **`command not found: aws`** → AWS CLI not installed; open a **new terminal** after installing
- **`password is empty`** → the `aws` part of the command failed, so Docker got no token
- **`container name is already in use`** → remove the old one with `docker rm -f <name>`
- **App can't reach the database** → both containers must be on the **same custom network**, and the names must match
- **`172.x.x.x` doesn't load in the browser** → that's the container's private IP; use `localhost:<port>` instead
- **`docker-compose` vs `docker compose`** → old vs new syntax; both work, and the space version is the modern one

### Security notes 
- Never put **passwords, AWS access keys or account IDs** in files you push; use placeholders
- `.env` is in **both** `.gitignore` and `.dockerignore`
- Logging in as **root** is fine for learning, but real teams use **IAM users** with limited permissions
- **Delete ECR repos** you don't need, to save credits 

## Important Docker commands to know

### Images
| Command | What it does |
|---|---|
| `docker images` | Lists all the images on my machine |
| `docker inspect <image-id>` | Shows detailed info about an image (layers, env vars, ports, settings) |
| `docker rmi <image-id>` | Removes an image I don't need |
| `docker system prune` | Cleans up **stopped containers, unused networks, dangling images and build cache** |
| `docker system prune -a` | Same, but also removes **every image not used by a container** ⚠️ |

### Containers
| Command | What it does |
|---|---|
| `docker ps` | Lists **running** containers |
| `docker ps -a` | Lists **all** containers, including stopped ones |
| `docker logs <name>` | Shows a container's output (first stop when something crashes 🔍) |
| `docker exec -it <name> bash` | Opens a terminal **inside** a running container |
| `docker stop <name>` | Stops a container |
| `docker rm <name>` | Deletes a stopped container (`-f` to force-remove a running one) |

> **Dangling image** = an old image with no name/tag left (shows as `<none>`), usually from rebuilding.

---

## Making images lighter: multi-stage builds

A **multi-stage build** uses **more than one `FROM`** in a Dockerfile:
- **Stage 1 (builder):** has all the heavy tools needed to **build** the app (compilers etc.)
- **Stage 2 (final):** a clean, light image that **only copies across what the app needs to run**

The build tools stay behind in stage 1, so they never end up in the final image. 🧳

👶 Like **baking in a messy kitchen** 🧑‍🍳 and only putting the **finished cake** in the box 🎂. The mixing bowls and flour stay in the kitchen.

### Why smaller images matter
- ⚡ **Quicker to pull** from a registry
- 🚀 **Quicker to deploy**
- 💾 **Take up less disk space** (and cost less to store in ECR)
- 🔒 **More secure**: fewer tools inside means less for an attacker to use

### Example idea (my Flask + MySQL app)
My app needs `gcc` only to **build** `mysqlclient`, not to run it, which makes it a good fit for multi-stage:

```dockerfile
# Stage 1: build
FROM python:3.12-slim AS builder
RUN apt-get update && apt-get install -y gcc pkg-config default-libmysqlclient-dev && rm -rf /var/lib/apt/lists/*
RUN pip wheel --wheel-dir /wheels flask mysqlclient

# Stage 2: final (no gcc!)
FROM python:3.12-slim
RUN apt-get update && apt-get install -y libmariadb3 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir /wheels/* && rm -rf /wheels
COPY . .
EXPOSE 5002
CMD ["python", "app.py"]
```

- `AS builder` → gives stage 1 a name
- `COPY --from=builder` → takes files **from stage 1** into the final image
- Compare sizes with `docker images` before and after 


## Today's commands (multi-stage builds and image names)

```bash
docker build -t my-sql-flask:multistage .   # build the image with a name and tag
docker images                               # list all images and compare sizes
docker images my-sql-flask:multistage       # show just this one image
docker inspect <image-id>                   # full details about an image
docker rmi <image-id>                       # delete an image
docker system prune                         # clean up stopped containers, unused networks, dangling images
```

### Image names: 3 parts
```
<username-or-registry> / <name> : <tag>
abdurahmandocker       / flask-mysql : v1
```
- **Where**: only needed when pushing to Docker Hub or ECR
- **Name**: any label you like (lowercase, no spaces), e.g. `arsenal-team`
- **Tag**: the version, defaults to `latest`
- The image name has **nothing to do** with `app.py`. It's just a label

### Multi-stage Dockerfile
```dockerfile
## Stage 1: build (heavy tools)
FROM python:3.12-slim AS build
RUN apt-get update && apt-get install -y gcc pkg-config default-libmysqlclient-dev && rm -rf /var/lib/apt/lists/*
RUN pip install --prefix=/install flask mysqlclient

## Stage 2: final (light)
FROM python:3.12-slim
RUN apt-get update && apt-get install -y libmariadb3 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY --from=build /install /usr/local
COPY . .
EXPOSE 5002
CMD ["python", "app.py"]
```
- Stage names should be **lowercase** (`AS build`), or Docker shows a warning
- `pip install` saves packages in Python's own folder, **not** `/app`, so copy them across with `--prefix=/install`
- If `apt-get` says `Unable to locate package`, check the error above it. `Unable to connect` = an **internet problem**, not your code. Just retry

### Why Flask?
Flask turns Python into a **website**. Without it, `app.py` could talk to MySQL, but a browser couldn't reach it.

---

## Templates (copy and fill in)

### app.py: basic Flask app
```python
from flask import Flask                 # import Flask

app = Flask(__name__)                   # create the app (always __name__, exactly like this)

@app.route('/')                         # web address (/ = homepage)
def home():                             # function name: any name you like
    return 'Hello, world!'              # what the page shows

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)  # 0.0.0.0 = reachable from outside the container
```

### Dockerfile: Python app
```dockerfile
FROM python:3.12-slim                   # base image (always first)
WORKDIR /app                            # folder inside the image
RUN apt-get update && apt-get install -y <system-tools> && rm -rf /var/lib/apt/lists/*
COPY . .                                # copy my code in
RUN pip install <python-packages>       # install Python packages
EXPOSE <port>                           # the port the app uses
CMD ["python", "app.py"]                # runs when the container starts (usually last)
```
> Rarely-changing steps at the top, often-changing ones lower down (layer caching).

### docker-compose.yml: app + database
```yaml
services:
  web:
    build: .                            # build from my Dockerfile...
    # image: <registry>/<name>:<tag>    # ...OR pull a ready-made image
    ports:
      - "<my-mac-port>:<container-port>"
    environment:
      DB_PASSWORD: ${DB_PASSWORD}       # read from .env
    depends_on:
      - <db-name>

  <db-name>:                            # MUST match host= in app.py
    image: mysql:8
    environment:
      MYSQL_ROOT_PASSWORD: ${DB_PASSWORD}
```

### .env (never pushed)
```
DB_PASSWORD=<your-password>
```

### The name rule 🏷️
DB service name in Compose (or `--name` with `docker run`) **=** `host=` in `app.py`.
Any name works, but it must match in both places. Then **rebuild**, because `app.py` is baked into the image.

### Advanced topics overview
- Container **orchestration**: managing lots of containers across lots of machines
- The difference between **Docker Swarm** and **Kubernetes**
- **Why and when** to use container orchestration tools

---

## What is container orchestration?
So far I've run a few containers on **one machine** with Docker Compose. In real companies, apps can run **hundreds of containers** across **many servers**. An orchestration tool **manages them automatically**:
- decides **which server** each container runs on
- **restarts** containers that crash
- **adds or removes** containers when traffic goes up or down
- spreads traffic across them (**load balancing**)

> Analogy: Docker Compose is a **manager for one café**. An orchestration tool is the **head office running a whole chain of cafés**. It opens new branches when it's busy and replaces staff who don't turn up.

---

## Brief overview of Kubernetes
- An open-source tool (originally built by **Google**) for managing a **fleet of containers**
- Often shortened to **K8s** (K + 8 letters + s)
- The **industry standard** for container orchestration
- Runs on any cloud: AWS (**EKS**), Google Cloud (**GKE**), Azure (**AKS**), or your own servers

---

## Docker Swarm vs Kubernetes

| | Docker Swarm | Kubernetes |
|---|---|---|
| **Auto-scaling** | No built-in auto-scaling (scale manually) | Auto-scales based on demand |
| **Community** | Good | Huge and very active |
| **Setting up a cluster** | Easy and quick | More challenging and complex |
| **API** | Uses the **Docker API** (limited to Docker's features) | Has its **own API**, not limited to Docker |
| **Learning curve** | Gentle: feels like Docker Compose | Steep: lots of new concepts |
| **Best for** | Small to medium projects, simple setups | Large-scale, production systems |
| **Used by companies** | Less common now | Industry standard |

> Swarm = simple and quick to start. Kubernetes = more powerful and more widely used, but harder to learn.

---

## Why use orchestration tools?
- **Manage large-scale deployments**: hundreds of containers across many servers
- **High availability**: if a server or container fails, the app keeps running
- **Auto-scaling**: adds containers when busy, removes them when quiet (saves money)
- **Self-healing / recovery**: crashed containers are restarted or replaced automatically
- **Simplifies operations**: describe what you want in a file, and the tool makes it happen
- **Reliability**: less manual work means fewer human mistakes
- **Resource utilisation**: packs containers onto servers efficiently, so less waste

### When do you need one?
| Situation | Tool |
|---|---|
| A few containers on one machine (learning, local dev) | **Docker Compose** |
| A small app across a few servers, kept simple | **Docker Swarm** |
| A large production app that needs scaling and high availability | **Kubernetes** |



## Docker command cheat sheet

### Setup and checks
| Command | What it does |
|---|---|
| `docker --version` | Shows the installed Docker version |
| `docker info` | Shows details about the Docker engine |
| `docker run hello-world` | Test run: pulls a tiny image and runs it to confirm Docker works |

### Images
| Command | What it does |
|---|---|
| `docker build -t <name>:<tag> .` | Builds an image from the Dockerfile in this folder (`.` = this folder) |
| `docker images` | Lists all images on my machine |
| `docker inspect <image-id>` | Shows full details about an image |
| `docker rmi <image-id>` | Deletes an image |
| `docker image prune` | Deletes dangling (`<none>`) images |
| `docker tag <image> <new-name>:<tag>` | Gives an image a new name/label (e.g. a registry address) |

### Containers
| Command | What it does |
|---|---|
| `docker run <image>` | Creates and starts a new container |
| `docker run -d <image>` | Runs it in the background (detached) |
| `docker run -p 5002:5002 <image>` | Maps my Mac's port to the container's port |
| `docker run --name <name> <image>` | Gives the container a name |
| `docker run --network <network> <image>` | Puts the container on a network |
| `docker run -e KEY=value <image>` | Passes an environment variable (e.g. a password) |
| `docker ps` | Lists running containers |
| `docker ps -a` | Lists all containers, including stopped ones |
| `docker stop <name>` | Stops a container |
| `docker start <name>` | Starts a stopped container again |
| `docker rm <name>` | Deletes a stopped container |
| `docker rm -f <name>` | Force-deletes a container, even if running |
| `docker logs <name>` | Shows a container's output (first stop when something crashes) |
| `docker exec -it <name> bash` | Opens a terminal inside a running container (`exit` to leave) |

### Networks
| Command | What it does |
|---|---|
| `docker network create <name>` | Creates a custom network (containers can find each other by name) |
| `docker network ls` | Lists networks (`bridge`, `host`, `none` + custom ones) |
| `docker network inspect <name>` | Shows which containers are on a network, and their IPs |

### Registries (Docker Hub / ECR)
| Command | What it does |
|---|---|
| `docker login` | Logs in to Docker Hub |
| `docker logout` | Logs out |
| `docker push <name>:<tag>` | Uploads an image to a registry |
| `docker pull <name>:<tag>` | Downloads an image from a registry |
| `aws --version` | Checks the AWS CLI is installed |
| `aws login` | Logs the AWS CLI in through the browser |
| `aws ecr get-login-password --region eu-west-2 \| docker login --username AWS --password-stdin <account-id>.dkr.ecr.eu-west-2.amazonaws.com` | Logs Docker in to ECR (token lasts 12 hours) |

### Docker Compose
| Command | What it does |
|---|---|
| `docker compose up` | Starts everything in `docker-compose.yml` (shows live logs; Ctrl+C stops it) |
| `docker compose up -d` | Starts everything in the background |
| `docker compose up --build` | Rebuilds images first (use after changing code) |
| `docker compose ps` | Lists the Compose containers |
| `docker compose logs` | Shows logs from all services |
| `docker compose config` | Shows the final config, with `.env` values filled in |
| `docker compose down` | Stops and removes the containers and the network |

> `docker-compose` (with a hyphen) is the old version of the command; `docker compose` (with a space) is the modern one.

### Clean-up
| Command | What it does |
|---|---|
| `docker system prune` | Removes stopped containers, unused networks, dangling images and build cache |
| `docker system prune -a` | Same, plus every image not used by a container (careful) |

### Images vs containers
- `docker images` = what's **saved** (the recipes)
- `docker ps` = what's **running** right now
- `docker run` = start a **new** container
- `docker exec` = go into a container that's **already running**