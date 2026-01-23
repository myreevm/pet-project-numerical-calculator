//export const baseUrl = 'http://127.0.0.1:5000'
export const baseUrl = import.meta.env.PROD ? 'https://numcalc.mooo.com' : import.meta.env.VITE_API_URL;

