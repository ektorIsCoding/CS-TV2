FROM ubuntu:latest
RUN apt-get update && apt-get install -y tcpdump tshark iputils-ping curl
# Keep the container running
CMD ["tail", "-f", "/dev/null"]