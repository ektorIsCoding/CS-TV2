FROM alpine:latest
RUN apk add --no-cache openssl bash
WORKDIR /pki
# Keep container alive
CMD ["tail", "-f", "/dev/null"]