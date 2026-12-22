# CoderCo Containers Challenge

## What I built
A multi-container application: a Flask web app that uses Redis to count page visits.
Each runs in its own container, and Docker Compose runs them together.

- `/` shows a welcome message
- `/count` increases a visit counter stored in Redis and displays it

## Files
| File | What it does |
|---|---|
| `challenge.py` | The Flask app. Sets up the two routes and connects to Redis |
| `Dockerfile` | Multi-stage build that packages the Flask app into an image |
| `docker-compose.yml` | Defines and runs the web and Redis containers together |
| `.dockerignore` | Keeps `.env` out of the Docker image |
| `screenshots/` | Proof the app is running |

## How to run it

1. Clone the repo
```bash
git clone https://github.com/Abdurahman-Git-Dev/coderco-devops-notes.git
```

2. Go into the challenge folder
```bash
cd coderco-devops-notes/Docker/challenge
```

3. Build and start both containers
```bash
docker compose up --build -d
```

4. Check both containers are running
```bash
docker compose ps
```

5. Open in the browser
- http://localhost:5001 (welcome page)
- http://localhost:5001/count (refresh to see the count go up)

6. Stop and remove the containers
```bash
docker compose down
```

## My approach

1. **.dockerignore and .env first** - I set these up before writing any code so nothing sensitive could end up in the image or on GitHub.
2. **challenge.py** - the main part of the project. This is where I set up Flask and connected it to Redis.
3. **Dockerfile** - I used the multi-stage layout I had learnt in the course. Stage 1 installs the packages, and stage 2 copies only what is needed, which keeps the image smaller. I tested it on its own with `docker build` and `docker run`. At first it failed with a missing Flask error, which I fixed. After that Flask started, but `/count` could not work yet because there was no Redis container, which is what Docker Compose solved.
4. **docker-compose.yml** - done last because it depends on the other files: `build: .` uses my Dockerfile, and the `redis` service name must match the host in challenge.py.
5. **README** - written at the end to explain what I built and learnt.

## Challenges and how I fixed them

**1. ModuleNotFoundError: No module named 'flask'**
- **Problem:** The container crashed on start because it could not find Flask.
- **Cause:** In stage 1, pip installed Flask into Python's own system folder, not the challenge folder. In stage 2 I only copied the challenge folder, so Flask was left behind.
- **Fix:** I added `--prefix=/install` to the pip install command so the packages went into one known folder, then used `COPY --from=build /install /usr/local` to carry that folder across to stage 2.

**2. Page would not load in the browser**
- **Problem:** The container was running, but localhost:5001 would not load.
- **Cause:** I used `docker run` without `-p`, so there was no connection from my Mac to the container. `EXPOSE` in the Dockerfile only documents the port; it does not open it.
- **Fix:** Mapped the port with `-p 5001:5001`, and later with `ports: - "5001:5001"` in docker-compose.yml.

**3. Port 5000 already in use**
- **Problem:** Port 5000 was already taken.
- **Cause:** On macOS, AirPlay Receiver uses port 5000.
- **Fix:** Used port 5001 instead.

**4. Redis "does not require authentication" warning**
- **Problem:** The Redis logs warned that it has no password.
- **Cause:** The official Redis image has no password by default.
- **Why it is OK here:** Redis has no `ports:` in docker-compose.yml, so it is not reachable from outside Docker. Only the web container can reach it over Docker's internal network. If Redis were exposed with `ports:`, it would need a password.

## What I learnt

- In a multi-stage build, only what you copy into the final stage exists there. Packages installed in stage 1 must be copied across, not just the code.
- `EXPOSE` only documents a port. `-p` or `ports:` is what actually connects the host to the container.
- Ports can clash with other programs. On macOS, AirPlay Receiver uses port 5000.
- A service with no `ports:` is only reachable inside Docker's network, which is why Redis is safe here without a password.
- Docker Compose puts containers on the same network, so the web container can reach Redis just by using the service name `redis` as the host.
- Testing each piece on its own (the Dockerfile first, then Compose) makes errors much easier to find.

## Screenshots

**Welcome page**
![Welcome page](screenshots/welcome-page.png)

**Visit counter**
![Count page](screenshots/count-page.png)

**Both containers running**
![Containers running](screenshots/compose-ps.png)