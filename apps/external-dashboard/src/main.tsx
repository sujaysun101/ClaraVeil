import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import { OsdkProvider } from "@osdk/react";
import App from "./App";
import { createFoundryClient } from "./lib/foundryClient";
import "./styles.css";

const client = createFoundryClient({
  clientId: import.meta.env.VITE_FOUNDRY_CLIENT_ID,
  apiUrl: import.meta.env.VITE_FOUNDRY_API_URL,
});

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <OsdkProvider client={client}>
      <BrowserRouter>
        <App />
      </BrowserRouter>
    </OsdkProvider>
  </React.StrictMode>,
);

