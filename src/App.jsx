import { Link, Navigate, Route, Routes } from "react-router-dom";
import AboutUs from "./components/AboutUs.jsx";
import CartItem from "./components/CartItem.jsx";
import Navbar from "./components/Navbar.jsx";
import ProductList from "./components/ProductList.jsx";

function HomePage() {
  return (
    <main>
      <section className="hero">
        <div className="hero__content">
          <span className="eyebrow">Un respiro natural para tu hogar</span>
          <h1>Paradise Nursery</h1>
          <p>
            Haz espacio para la calma. Descubre plantas que llenan tus días de
            vida y cada rincón de naturaleza.
          </p>
          <Link className="button button--light" to="/plants">
            Comenzar <span aria-hidden="true">→</span>
          </Link>
        </div>
        <div className="hero__note">
          <span aria-hidden="true">✳</span> Cultiva tu propio paraíso
        </div>
      </section>
      <AboutUs />
    </main>
  );
}

export default function App() {
  return (
    <div className="app-shell">
      <Navbar />
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/plants" element={<ProductList />} />
        <Route path="/cart" element={<CartItem />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
      <footer className="site-footer">
        <Link className="brand brand--footer" to="/">
          <span className="brand__mark" aria-hidden="true">✳</span>
          <span>Paradise Nursery</span>
        </Link>
        <p>Un poco de verde hace la vida más bonita.</p>
        <span>© {new Date().getFullYear()} Paradise Nursery</span>
      </footer>
    </div>
  );
}
