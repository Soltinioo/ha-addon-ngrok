ARG BUILD_FROM
FROM ${BUILD_FROM}
ARG BUILD_ARCH

RUN set -eux; \
    apk add --no-cache ca-certificates curl jq; \
    case "${BUILD_ARCH}" in amd64) arch=amd64;; aarch64) arch=arm64;; *) exit 1;; esac; \
    curl --fail --location --retry 3 --proto '=https' \
        "https://bin.ngrok.com/c/bNyj1mQVY4c/ngrok-v3-stable-linux-${arch}.tgz" \
        --output /tmp/ngrok.tgz; \
    tar -xzf /tmp/ngrok.tgz -C /usr/local/bin ngrok; \
    rm /tmp/ngrok.tgz; \
    chmod 0755 /usr/local/bin/ngrok; \
    actual="$(ngrok version)"; \
    echo "Downloaded $actual (required: stable >=3.39.16 and <4)"; \
    printf '%s\n' "$actual" | awk -F '[ .]' 'NF == 5 && $1 == "ngrok" && $2 == "version" && $3 == "3" && $4 ~ /^[0-9]+$/ && $5 ~ /^[0-9]+$/ && ($4+0 > 39 || ($4+0 == 39 && $5+0 >= 16)) { ok=1 } END { exit !(NR == 1 && ok) }'

COPY rootfs /
RUN chmod 0755 /etc/s6-overlay/s6-rc.d/ngrok/run /etc/s6-overlay/s6-rc.d/ngrok/finish
