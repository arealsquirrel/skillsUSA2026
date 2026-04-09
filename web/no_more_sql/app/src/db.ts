import { MongoClient, Db } from 'mongodb';
import config from './config';

const client = new MongoClient(config.DB);

let db: Db;

export const connectDb = async () => {
    if (!db) { 
        await client.connect();
        db = client.db('app');
    }

    return db;
};

export const getDb = () => {
    if (!db)
        throw new Error('Database not connected yet!');
    return db;
};
