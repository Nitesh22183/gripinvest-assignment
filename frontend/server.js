const express = require('express');
const path = require('path');
const app = express();

// This line is crucial! It tells Express to look for index.html in the 'public' folder
app.use(express.static(path.join(__dirname, 'public')));

app.listen(3000, () => {
    console.log('Frontend running on http://localhost:3000');
});
