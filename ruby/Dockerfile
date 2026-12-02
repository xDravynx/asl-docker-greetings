FROM ruby:3-alpine
RUN apk add --no-cache tzdata
WORKDIR /app
COPY app.rb .
EXPOSE 8083
CMD ["ruby", "app.rb"]