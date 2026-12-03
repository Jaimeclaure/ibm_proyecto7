const express = require("express");
const books = require("./booksdb.js");

const general = express.Router();
const normalize = (value) => value.trim().toLowerCase();

general.get("/", (req, res) => {
  res.status(200).json(books);
});

general.get("/isbn/:isbn", (req, res) => {
  const book = books[req.params.isbn];

  if (!book) {
    return res.status(404).json({ message: "Book not found" });
  }

  return res.status(200).json(book);
});

general.get("/author/:author", (req, res) => {
  const author = normalize(req.params.author);
  const matches = Object.entries(books)
    .filter(([, book]) => normalize(book.author) === author)
    .map(([isbn, book]) => ({ isbn, ...book }));

  return res.status(200).json(matches);
});

general.get("/title/:title", (req, res) => {
  const title = normalize(req.params.title);
  const matches = Object.entries(books)
    .filter(([, book]) => normalize(book.title) === title)
    .map(([isbn, book]) => ({ isbn, ...book }));

  return res.status(200).json(matches);
});

module.exports = { general };
