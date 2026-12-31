FROM nginx:1.27-alpine

LABEL org.opencontainers.image.title="RasterPDF" \
      org.opencontainers.image.description="Local browser PDF to image-only PDF converter" \
      org.opencontainers.image.licenses="MITNC-1.1"

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY rasterpdf.html /usr/share/nginx/html/index.html
COPY vendor /usr/share/nginx/html/vendor

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget --quiet --spider http://127.0.0.1/ || exit 1
