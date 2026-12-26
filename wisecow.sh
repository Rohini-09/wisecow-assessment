#!/usr/bin/env bash

SRVPORT=4499

# Check required commands
command -v fortune >/dev/null 2>&1 || {
    echo "fortune is missing"
    exit 1
}

command -v cowsay >/dev/null 2>&1 || {
    echo "cowsay is missing"
    exit 1
}

command -v nc >/dev/null 2>&1 || {
    echo "netcat is missing"
    exit 1
}

echo "Wisecow server started on port $SRVPORT"

# Start the web server
while true; do
    {
        printf 'HTTP/1.1 200 OK\r\n'
        printf 'Content-Type: text/html; charset=utf-8\r\n'
        printf 'Connection: close\r\n'
        printf '\r\n'

        printf '<pre>'
        fortune | cowsay
        printf '</pre>'
    } | nc -l -p "$SRVPORT" -q 1
done
