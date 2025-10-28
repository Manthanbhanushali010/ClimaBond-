# Deployment Instructions

This document provides instructions on how to deploy the Predictive Project Delay and Risk Quantification (PDRQ) application using Docker.

## Prerequisites

- Docker
- Docker Compose

## Deployment Steps

1.  **Clone the Repository**:
    If you haven't already, clone the project repository to your local machine or server.
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Configure Environment Variables**:
    The application uses a `.env` file to manage environment variables. A sample file is not provided, so you will need to create one in the `backend` directory:
    ```bash
    # backend/.env
    POSTGRES_USER=your_user
    POSTGRES_PASSWORD=your_secret_password
    POSTGRES_DB=your_database_name
    DATABASE_URL=postgresql://your_user:your_secret_password@app-db:5432/your_database_name
    ```
    Make sure to replace the placeholder values with your actual database credentials.

3.  **Run the Deployment Script**:
    A `deploy.sh` script is provided to simplify the deployment process. This script will build the production Docker images and start the services in detached mode.

    To run the script, execute the following command from the root of the project:
    ```bash
    ./deploy.sh
    ```
    This will start the backend application and the PostgreSQL database.

## Accessing the Application

- **API**: The FastAPI backend will be accessible at `http://localhost:8000`. You can check the health of the service at `http://localhost:8000/health`.
- **Database**: The PostgreSQL database will be accessible on port `5432`.

## Stopping the Application

To stop the running services, you can use the following command:
```bash
docker compose -f docker-compose.prod.yml down
```
