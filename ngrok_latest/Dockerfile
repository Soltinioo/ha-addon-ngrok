ARG BUILD_FROM
FROM ${BUILD_FROM}
ARG BUILD_ARCH
ARG NGROK_VERSION=3.39.16

RUN set -eux; \
    apk add --no-cache ca-certificates curl jq; \
    case "${BUILD_ARCH}" in amd64) arch=amd64;; aarch64) arch=arm64;; *) exit 1;; esac; \
    curl --fail --location --retry 3 --proto '=https' \
        "https://bin.ngrok.com/c/bNyj1mQVY4c/ngrok-v3-${NGROK_VERSION}-linux-${arch}.tgz" \
        --output /tmp/ngrok.tgz; \
    tar -xzf /tmp/ngrok.tgz -C /usr/local/bin ngrok; \
    rm /tmp/ngrok.tgz; \
    chmod 0755 /usr/local/bin/ngrok; \
    test "$(ngrok version)" = "ngrok version ${NGROK_VERSION}"

COPY rootfs /
RUN chmod 0755 /etc/s6-overlay/s6-rc.d/ngrok/run /etc/s6-overlay/s6-rc.d/ngrok/finish
