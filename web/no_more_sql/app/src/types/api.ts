import { Request } from 'express';
import { ParamsDictionary } from 'express-serve-static-core'
import { ObjectId } from 'mongodb';

export interface User {
    _id: ObjectId;
    username: string;
    password: string;
}

export interface Note {
    _id: ObjectId;
    userId: ObjectId;
    text: string;
}

export interface LoginRequest {
    username: string;
    password: string;
}

export interface CommonResponse {
    success: boolean;
    error?: string;
}

export interface GetNotesResponse {
    notes?: Note[];
    error?: string;
}

export interface SelfResponse {
    user?: {
        _id: ObjectId;
        username: string;
    }
    error?: string;
}

export interface AuthenticatedRequest<
    P = ParamsDictionary, 
    ResBody = any, 
    ReqBody = any
> extends Request<P, ResBody, ReqBody> {
    signedCookies: {
        session: string | null;
    }
}
