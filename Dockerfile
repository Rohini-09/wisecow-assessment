
# Use Ubuntu as the base image
FROM ubuntu:24.04

# Install required dependencies
RUN apt-get update && apt-get install -y \
    bash \
    python3 \
    fortune-mod \
    cowsay \
    netcat-openbsd \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Add Ubuntu games directory to PATH
ENV PATH="/usr/games:${PATH}"

# Set working directory
WORKDIR /app

# Copy application into container
COPY wisecow.sh .
COPY server.py .

# Create a non-root user and set permissions
RUN useradd --system --no-create-home --shell /usr/sbin/nologin wisecow \
    && chmod +x wisecow.sh \
    && chown -R wisecow:wisecow /app

# Run application as non-root user
USER wisecow

# Expose application port
EXPOSE 4499

# Start the application
CMD ["python3", "server.py"]
