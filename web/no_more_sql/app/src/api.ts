import { Router, Request, Response } from 'express';
import { ObjectId } from 'mongodb';
import { getDb } from './db';
import { 
    LoginRequest, 
    CommonResponse, 
    User, 
    AuthenticatedRequest, 
    Note, 
    SelfResponse, 
    GetNotesResponse
} from './types/api';

const api = Router();

const encodeSession = (id: ObjectId): string => {
    return Buffer.from(id.toString(), 'utf8').toString('base64');
};

const decodeSession = (session: string): ObjectId => {
    return new ObjectId(Buffer.from(session, 'base64').toString('utf8'));
};

api.post('/login', async (req: Request<{}, CommonResponse, LoginRequest>, res: Response<CommonResponse>) => {
    const username = req.body.username;
    const password = req.body.password;
    
    const db = getDb();
    const users = db.collection<User>('users');
    const user = await users.findOne({
        username: username, 
        password: password 
    });
    
    if (!user) {
        return res.status(400).json({
            success: false,
            error: 'Invalid username or password' 
        });
    }

    const sessionCookie = encodeSession(user._id);
    res.cookie('session', sessionCookie, { 
        signed: true,
        httpOnly: true 
    });

    return res.json({
        success: true
    });
});

api.delete('/logout', async (_, res: Response<CommonResponse>) => {
    res.clearCookie('session');
    res.json({
        success: true
    });
});

api.get('/self', async (req: AuthenticatedRequest<{}, SelfResponse, {}>, res: Response<SelfResponse>) => {
    const session = req.signedCookies.session;
    if (!session) {
        return res.json({
            error: 'Not logged in'
        })
    }

    const id = decodeSession(session);
   
    const db = getDb();
    const users = db.collection<User>('users');
    const user = await users.findOne({
        _id: id
    });

    if (!user) {
        return res.status(400).json({
            error: 'User does not exist'
        });
    }

    return res.json({
        user: {
            _id: id,
            username: user?.username
        }
    })
});

api.get('/notes', async (req: AuthenticatedRequest<{}, GetNotesResponse, {}>, res: Response<GetNotesResponse>) => {
    const session = req.signedCookies.session;
    if (!session) {
        return res.json({
            error: 'Not logged in'
        });
    }

    const id = decodeSession(session);

    const db = getDb();
    const notes = db.collection<Note>('notes');
    const userNotes = await notes.find({
        userId: new ObjectId(id)
    }).toArray();

    return res.json({
        notes: userNotes
    });
});

export default api;
