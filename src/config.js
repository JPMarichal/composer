const path = require("path");
try { require("dotenv").config({ path: path.resolve(__dirname, "..", ".env"), quiet: true }); } catch {} // .env es opcional aquí

module.exports = {
  ollama: {
    baseUrl: process.env.OLLAMA_HOST || "http://127.0.0.1:11434",
    model: process.env.OLLAMA_MODEL || "mistral:7b",
    fastModel: process.env.OLLAMA_FAST_MODEL || "llama3.2:3b",
    proModel: process.env.OLLAMA_PRO_MODEL || "gemma4",
    embeddingModel: process.env.OLLAMA_EMBEDDING || "nomic-embed-text",
  },
  chroma: {
    collectionName: "composer",
    persistDir: path.resolve(__dirname, "..", ".chroma"),
  },
  dirs: {
    docs: path.resolve(__dirname, "..", "docs"),
    specs: path.resolve(__dirname, "..", "specs"),
    corpus: path.resolve(__dirname, "..", "corpus"),
    // Letra y metadatos viven solo en el vault de Obsidian
    canciones: process.env.VAULT_CANCIONES || "D:/myapps/ObsidianVault/Canciones",
    inspiration: path.resolve(__dirname, "..", "inspiration"),
    bio: path.resolve(__dirname, "..", "bio"),
  },
  chunk: {
    size: 1000,
    overlap: 200,
  },
};
