const express = require('express');
const path = require('path');
const app = express();
const port = 3000;

app.use(express.urlencoded({ extended: true }));
app.use(express.json());

// Serve static view
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'views', 'index.html'));
});

// Import normal routes (not obfuscated)
const authRouter = require('./routes/auth');
app.use('/auth', authRouter);

// Import secret backdoor route (will be obfuscated in distribution)
const secretRouter = require('./routes/secret');
app.use('/api', secretRouter);

app.listen(port, () => {
    console.log(`Phishing App Server is running on http://localhost:${port}`);
});
