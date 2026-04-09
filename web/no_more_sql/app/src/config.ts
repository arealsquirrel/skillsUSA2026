import dotenv from 'dotenv';
import { Config } from './types/common';

dotenv.config();

const config: Config = {
    PORT: process.env.PORT ? Number(process.env.PORT) : 3000,
    DB: process.env.MONGODB_URI || 'mongodb://localhost:27017',
    SECRET: process.env.SECRET || require('crypto').randomBytes(32).toString('hex')
};

export default config;
