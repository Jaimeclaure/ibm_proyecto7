const express = require("express");
const { general } = require("./router/general.js");

const app = express();
const port = Number(process.env.PORT) || 5000;

app.use(express.json());
app.use("/", general);

app.listen(port, () => {
  console.log(`ExpressBookReviews API listening on port ${port}`);
});
