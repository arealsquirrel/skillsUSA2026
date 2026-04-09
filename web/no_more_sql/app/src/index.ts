import express from 'express';
import cookieParser from 'cookie-parser';
import path from 'path';
import config from './config';
import api from './api';
import { connectDb } from './db';

const app = express();

app.use(express.static(path.join(__dirname, '../public')));
app.use(express.json());
app.use(cookieParser(config.SECRET));
app.use('/api', api);

connectDb().then(() => {
    app.listen(config.PORT, () => {
        console.log(`Server running at http://localhost:${config.PORT}`);
    });
});
