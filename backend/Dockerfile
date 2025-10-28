# ---- Builder Stage ----
# This stage installs all Python dependencies.
FROM python:3.9-slim as builder

# Set the working directory
WORKDIR /app

# Install build dependencies
RUN pip install --upgrade pip

# Copy and install project dependencies
COPY requirements.txt .
RUN pip wheel --no-cache-dir --wheel-dir /app/wheels -r requirements.txt


# ---- Production Stage ----
# This stage creates the final, lean production image.
FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Create a non-root user and group
RUN addgroup --system app && adduser --system --group app

# Copy installed dependencies from the builder stage
COPY --from=builder /app/wheels /wheels
RUN pip install --no-cache /wheels/*

# Copy the application code
COPY . .

# Change ownership of the app directory
RUN chown -R app:app /app

# Switch to the non-root user
USER app

# Expose the port the app runs on
EXPOSE 8000

# Specify the command to run on container start using gunicorn
CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "-w", "4", "-b", "0.0.0.0:8000", "main:app"]
