# Stage 1: Compile
FROM eclipse-temurin:21-jdk-alpine AS builder
WORKDIR /app
COPY GreetingServer.java .
RUN javac GreetingServer.java

# Stage 2: Runtime
FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
COPY --from=builder /app/GreetingServer.class .
EXPOSE 8082
CMD ["java", "GreetingServer"]