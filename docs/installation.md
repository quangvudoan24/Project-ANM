# Project ANM - Installation Guide

## 1. System Requirements

Required software:

- Windows 10/11 or compatible operating system.
- Python 3.11 or later.
- pip package manager.
- Docker Desktop.
- Git (for source code management).

Recommended tools:

- Visual Studio Code.
- PowerShell.

## 2. Clone the Project

Clone the repository:

```powershell
git clone <REPOSITORY_URL>
cd Project-ANM
```

Replace `<REPOSITORY_URL>` with the actual repository URL.

## 3. Create Python Virtual Environment

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 4. Install Dependencies

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install project dependencies:

```powershell
python -m pip install -r requirements.txt
```

## 5. Configure Environment Variables

The application supports environment variables through a `.env` file in the project root.

Example:

```env
SERVER_HOST=0.0.0.0
SERVER_PORT=5000
DEBUG=False
LOG_LEVEL=INFO
ENVIRONMENT=development
```

The application uses default values if optional environment variables are not defined.

Do not commit passwords, API keys, or other sensitive information.

## 6. Verify the Environment

Run:

```powershell
python scripts/test_environment.py
```

The environment check should report:

`ENVIRONMENT CHECK: PASSED`

## 7. Start the Flask Server

Run:

```powershell
python scripts/start_server.py
```

Default server address:

`http://127.0.0.1:5000`

Available endpoints:

- `http://127.0.0.1:5000/health`
- `http://127.0.0.1:5000/api/health`
- `http://127.0.0.1:5000/api/system/status`
- `http://127.0.0.1:5000/api/metrics/latest`
- `http://127.0.0.1:5000/metrics`

Keep the Flask process running while using the infrastructure services.

## 8. Start Prometheus

Make sure Docker Desktop is running.

From the project root:

```powershell
docker compose -p project-anm -f docker-compose.yml up -d
```

Prometheus address:

`http://localhost:9090`

Check container status:

```powershell
docker ps
```

Check Prometheus targets:

`http://localhost:9090/api/v1/targets`

The Project ANM target should report `UP` when the Flask server is reachable.

## 9. Start Nginx

Nginx is deployed as a separate Docker container.

Run:

```powershell
docker run -d `
  --name anm-nginx `
  --restart unless-stopped `
  -p 8080:80 `
  --add-host host.docker.internal:host-gateway `
  -v "${PWD}/config/nginx/nginx.conf:/etc/nginx/nginx.conf:ro" `
  nginx:stable
```

If the container already exists, inspect it first:

```powershell
docker ps -a --filter "name=anm-nginx"
```

Nginx health endpoint:

`http://localhost:8080/nginx-health`

Access the Flask API through Nginx:

`http://localhost:8080/api/health`

## 10. Start Grafana

Grafana is deployed as a separate Docker container.

If the image is not available locally:

```powershell
docker pull grafana/grafana:latest
```

Start Grafana:

```powershell
docker run -d `
  --name anm-grafana `
  --restart unless-stopped `
  -p 3000:3000 `
  --add-host host.docker.internal:host-gateway `
  -v "${PWD}/config/grafana/provisioning:/etc/grafana/provisioning:ro" `
  -v "${PWD}/config/grafana/dashboards:/var/lib/grafana/dashboards:ro" `
  grafana/grafana:latest
```

If the container already exists, inspect it before creating another one.

Grafana address:

`http://localhost:3000`

The default Grafana username is commonly `admin`. Use the configured administrator password.

The Project ANM Prometheus data source and dashboard are provisioned from the project configuration.

## 11. Run Automated Tests

Run Server tests:

```powershell
python -m pytest src/tests/test_server.py -v
```

Run Common tests:

```powershell
python -m pytest src/tests/test_common.py -v
```

Run both test modules:

```powershell
python -m pytest src/tests/test_server.py src/tests/test_common.py -v
```

## 12. Submit Metrics

Example PowerShell request:

```powershell
$body = @{
    timestamp = (Get-Date).ToUniversalTime().ToString("o")
    cpu_usage = 45.5
    ram_usage = 60.2
    network_in = 1200
    network_out = 850
    request_rate = 150
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:5000/api/metrics" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

The example values are test data for API verification, not live hardware measurements.

## 13. Troubleshooting

### Flask server cannot start

- Check whether port 5000 is already in use.
- Verify Python dependencies.
- Run the environment check script.

### Prometheus target is DOWN

- Ensure Flask is running.
- Check `config/prometheus/prometheus.yml`.
- Verify Docker can reach `host.docker.internal:5000`.

### Nginx cannot connect to Flask

- Ensure Flask is running on port 5000.
- Check the Nginx container logs:

```powershell
docker logs anm-nginx
```

### Grafana cannot connect to Prometheus

- Ensure Prometheus is running.
- Verify the Grafana data source URL:

`http://host.docker.internal:9090`

- Use Save & test in Grafana.

### SQLite database

The database is automatically initialized by the Flask application.

Database path:

`data/metrics.db`

## 14. Important Notes

- Start Flask before checking Prometheus scraping.
- Do not commit `.env` files containing secrets.
- Do not delete project Docker volumes unless the team agrees.
- Do not stop or modify containers belonging to other projects.
- Monitoring, Detection, and Mitigation modules must be integrated according to the shared module contracts.
- Perform DoS and mitigation experiments only in the authorized laboratory environment.
