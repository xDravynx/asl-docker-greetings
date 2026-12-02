require 'socket'

server = TCPServer.new('0.0.0.0', 8083)
puts "Ruby greeting server listening on port 8083..."

loop do
  client = server.accept
  _request = client.gets
  local_time = Time.now.strftime("%Y-%m-%d %H:%M:%S %Z")
  body = "Hello from Ruby! Local time: #{local_time}"

  client.print "HTTP/1.1 200 OK\r\n" \
               "Content-Type: text/plain\r\n" \
               "Content-Length: #{body.bytesize}\r\n" \
               "Connection: close\r\n\r\n" \
               "#{body}"
  client.close
end