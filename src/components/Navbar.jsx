import { NavLink } from "react-router-dom";
import { useSelector } from "react-redux";
import { selectCartQuantity } from "../redux/CartSlice.jsx";

export default function Navbar() {
  const cartQuantity = useSelector(selectCartQuantity);

  return (
    <header className="site-header">
      <NavLink className="brand" to="/" aria-label="Paradise Nursery, inicio">
        <span className="brand__mark" aria-hidden="true">✳</span>
        <span>Paradise Nursery</span>
      </NavLink>
      <nav className="main-nav" aria-label="Navegación principal">
        <NavLink to="/" end className={({ isActive }) => isActive ? "nav-link is-active" : "nav-link"}>
          Inicio
        </NavLink>
        <NavLink to="/plants" className={({ isActive }) => isActive ? "nav-link is-active" : "nav-link"}>
          Plantas
        </NavLink>
        <NavLink
          to="/cart"
          className={({ isActive }) => isActive ? "nav-link nav-link--cart is-active" : "nav-link nav-link--cart"}
          aria-label={`Carrito, ${cartQuantity} ${cartQuantity === 1 ? "artículo" : "artículos"}`}
        >
          <span aria-hidden="true">♧</span>
          <span>Carrito</span>
          <span className="cart-count" aria-live="polite">{cartQuantity}</span>
        </NavLink>
      </nav>
    </header>
  );
}
