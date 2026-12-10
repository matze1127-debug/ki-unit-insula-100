ARG BLENDER_IMAGE=lscr.io/linuxserver/blender:5.3.0-ls250@sha256:8590f5a26f54ddcc64a0e12c233fd2696aa9e36924c6d5176c5d09b952462198
FROM ${BLENDER_IMAGE}

USER root
COPY install-bonsai.sh /custom-cont-init.d/30-install-bonsai
RUN chmod 0755 /custom-cont-init.d/30-install-bonsai

LABEL org.opencontainers.image.title="KI Unit Bonsai BIM"
LABEL org.opencontainers.image.description="LinuxServer Blender browser desktop with Bonsai BIM installation bootstrap"
LABEL org.opencontainers.image.source="https://extensions.blender.org/add-ons/bonsai/"
