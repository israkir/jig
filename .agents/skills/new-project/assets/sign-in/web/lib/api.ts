/** The API, reached from the web server only. The browser stays on this app's address. */
export const API_ORIGIN = process.env.API_ORIGIN ?? "http://127.0.0.1:{{api_port}}";
