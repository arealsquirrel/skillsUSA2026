export interface Config {
    PORT: number;
    DB: string;
    SECRET: string;
}

export interface AppError extends Error {
    status?: number;
}
