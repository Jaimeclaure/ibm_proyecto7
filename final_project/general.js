const axios = require("axios");

const api = axios.create({
  baseURL: process.env.BOOKS_API_URL || "http://localhost:5000",
  timeout: 10000,
});

function encodeSegment(value, name) {
  if (value === undefined || value === null || String(value).trim() === "") {
    throw new TypeError(`${name} is required`);
  }

  return encodeURIComponent(String(value).trim());
}

async function getAllBooks() {
  const response = await api.get("/");
  return response.data;
}

async function getBookByISBN(isbn) {
  const response = await api.get(`/isbn/${encodeSegment(isbn, "ISBN")}`);
  return response.data;
}

async function getBooksByAuthor(author) {
  const response = await api.get(`/author/${encodeSegment(author, "Author")}`);
  return response.data;
}

async function getBooksByTitle(title) {
  const response = await api.get(`/title/${encodeSegment(title, "Title")}`);
  return response.data;
}

module.exports = {
  getAllBooks,
  getBookByISBN,
  getBooksByAuthor,
  getBooksByTitle,
};
