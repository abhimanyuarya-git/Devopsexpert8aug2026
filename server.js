const http = require('http');
const PORT = process.env.PORT || 3000;

http.createServer((req, res) => {
  if (req.url === '/health') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    return res.end(JSON.stringify({ status: 'ok', uptime: process.uptime() }));
  }
  res.writeHead(200, { 'Content-Type': 'text/plain' });
  res.end('Hello from Jenkins pipeline triggered via Github\n');
}).listen(PORT, () => console.log(`listening on ${PORT}`));
