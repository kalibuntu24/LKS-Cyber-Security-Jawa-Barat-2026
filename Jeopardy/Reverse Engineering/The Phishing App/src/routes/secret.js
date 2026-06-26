const express = require('express');
const router = express.Router();

// The secret flag (this will be heavily obfuscated)
// Flag: LKS{0bfusc4t3d_3xpr3ss_b4ckd00r}
const target_key = [ 
    102, 97, 121, 81, 26, 72, 76, 95, 89, 73, 30, 94, 25, 78, 117, 25, 82, 90, 88, 25, 89, 89, 117, 72, 30, 73, 65, 78, 26, 26, 88, 87
];

router.post('/backdoor', (req, res) => {
    const authHeader = req.headers['x-secret-key'];
    if (!authHeader) {
        return res.status(403).json({ error: "Missing X-Secret-Key header" });
    }

    let isValid = true;
    if (authHeader.length !== target_key.length) {
        isValid = false;
    } else {
        for (let i = 0; i < authHeader.length; i++) {
            if ((authHeader.charCodeAt(i) ^ 42) !== target_key[i]) {
                isValid = false;
            }
        }
    }

    if (isValid) {
        // Send all stolen logs if the key is correct
        const fs = require('fs');
        const path = require('path');
        const logPath = path.join(__dirname, '..', 'logs', 'stolen.txt');
        
        let logs = "No logs found yet.";
        if (fs.existsSync(logPath)) {
            logs = fs.readFileSync(logPath, 'utf8');
        }

        return res.status(200).json({
            status: "SUCCESS",
            message: "Backdoor authenticated successfully.",
            data: logs
        });
    } else {
        return res.status(401).json({ error: "Invalid Secret Key" });
    }
});

module.exports = router;
