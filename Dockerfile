# Start by building the application.
FROM golang:1.24 as build

WORKDIR /go/src/app
COPY . .

RUN go mod download
RUN CGO_ENABLED=0 go build -o /go/bin/app


# Now create the final image with the application and its dependencies.
FROM alpine:3.22 as base

ARG TENV_VERSION=4.7.6
ENV TERRAGRUNT_VERSION=0.84.0
ENV TERRAMATE_VERSION=0.14.2

# Install any dependencies needed for the application.
RUN apk add --no-cache wget tar git openssh-client

# Install tenv
RUN wget -q https://github.com/tofuutils/tenv/releases/download/v${TENV_VERSION}/tenv_v${TENV_VERSION}_Linux_x86_64.tar.gz \
    -O tenv.tar.gz && \
    tar -xzf tenv.tar.gz -C /usr/local/bin && \
    rm tenv.tar.gz && \
    tenv --version

RUN tenv tg install ${TERRAGRUNT_VERSION} && \
    tenv tm install ${TERRAMATE_VERSION}

WORKDIR /app
COPY --from=build /go/bin/app .

CMD ["/app/app"]