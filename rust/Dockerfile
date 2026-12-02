# Stage 1: Build
FROM rust:1-slim AS builder
WORKDIR /usr/src/app
COPY Cargo.toml ./
COPY src ./src
RUN cargo build --release

# Stage 2: Runtime
FROM debian:bookworm-slim
COPY --from=builder /usr/src/app/target/release/rust-greeting /usr/local/bin/rust-greeting
EXPOSE 8081
CMD ["rust-greeting"]