import { defineConfig } from "vite";
import react from "@vitejs/plugin-react-swc";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      // Proxy FastAPI requests
      "^/validate": {
        target: "http://localhost:8001",
        changeOrigin: true,
        secure: false,
      },
      "^/health": {
        target: "http://localhost:8001",
        changeOrigin: true,
        secure: false,
      },
      // Proxy Django admin (if needed)
      "^/admin": {
        target: "http://localhost:8000",
        changeOrigin: true,
        secure: false,
      },
    },
  },
});


