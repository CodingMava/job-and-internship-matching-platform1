const express = require('express');
const http = require('http');
const { Server } = require('socket.io');
const { createClient } = require('redis');

const app = express();
const server = http.createServer(app);
// Allow CORS for all for demo purposes
const io = new Server(server, {
    cors: {
        origin: "*",
        methods: ["GET", "POST"]
    }
});

const REDIS_HOST = process.env.REDIS_HOST || 'localhost';
const REDIS_PORT = process.env.REDIS_PORT || 6379;

// Interface for Redis
(async () => {
    const subscriber = createClient({
        url: `redis://${REDIS_HOST}:${REDIS_PORT}`
    });

    subscriber.on('error', (err) => console.log('Redis Client Error', err));

    await subscriber.connect();
    console.log(`Connected to Redis at ${REDIS_HOST}:${REDIS_PORT}`);

    // Subscribe to all user channels (pattern matching or just one global channel).
    // Better approach: Separate channel per user or one global 'application_updates' channel.
    // The Django app publishes to specific channels e.g. "user_1".
    // We need to subscribe to pattern "user_*"

    await subscriber.pSubscribe('user_*', (message, channel) => {
        console.log(`Received message from ${channel}: ${message}`);
        // Channel is 'user_{id}'
        // We emit to a socket room with the same name
        io.to(channel).emit('notification', JSON.parse(message));
    });

})();

io.on('connection', (socket) => {
    console.log('A user connected:', socket.id);

    // Client should emit 'join' with their user ID
    socket.on('join', (userId) => {
        const room = `user_${userId}`;
        socket.join(room);
        console.log(`User ${userId} joined room ${room}`);
    });

    socket.on('disconnect', () => {
        console.log('User disconnected');
    });
});

const PORT = 3000;
server.listen(PORT, () => {
    console.log(`Real-time service running on port ${PORT}`);
});
