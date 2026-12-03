import { Link } from "react-router-dom";
import { useDispatch, useSelector } from "react-redux";
import {
  decrementQuantity,
  incrementQuantity,
  removeFromCart,
  selectCartItems,
  selectCartTotal,
} from "../redux/CartSlice.jsx";

function plantImage(image) {
  return `https://images.unsplash.com/${image}?auto=format&fit=crop&w=240&q=80`;
}

export default function CartItem() {
  const dispatch = useDispatch();
  const items = useSelector(selectCartItems);
  const total = useSelector(selectCartTotal);

  return (
    <main className="cart-page section-wrap">
      <div className="page-heading">
        <div>
          <span className="eyebrow">Tu selección</span>
          <h1>Tu carrito</h1>
        </div>
        <Link className="text-link" to="/plants">← Seguir explorando</Link>
      </div>

      {items.length === 0 ? (
        <section className="empty-cart">
          <span className="empty-cart__icon" aria-hidden="true">♧</span>
          <h2>Tu carrito está esperando un poco de verde.</h2>
          <p>Explora nuestra colección y encuentra una planta para tu espacio.</p>
          <Link className="button button--primary" to="/plants">Ver plantas</Link>
        </section>
      ) : (
        <div className="cart-layout">
          <section className="cart-list" aria-label="Productos en el carrito">
            {items.map((item) => (
              <article className="cart-row" key={item.id}>
                <img className="cart-row__image" src={plantImage(item.image)} alt={item.name} />
                <div className="cart-row__info">
                  <h2>{item.name}</h2>
                  <p>${item.price.toFixed(2)} <span>por planta</span></p>
                  <button
                    className="remove-button"
                    type="button"
                    onClick={() => dispatch(removeFromCart(item.id))}
                  >
                    Eliminar
                  </button>
                </div>
                <div className="quantity-control" aria-label={`Cantidad de ${item.name}`}>
                  <button
                    type="button"
                    aria-label={`Disminuir cantidad de ${item.name}`}
                    onClick={() => dispatch(decrementQuantity(item.id))}
                  >
                    −
                  </button>
                  <span aria-live="polite">{item.quantity}</span>
                  <button
                    type="button"
                    aria-label={`Aumentar cantidad de ${item.name}`}
                    onClick={() => dispatch(incrementQuantity(item.id))}
                  >
                    +
                  </button>
                </div>
                <strong className="cart-row__subtotal">
                  ${(item.price * item.quantity).toFixed(2)}
                </strong>
              </article>
            ))}
          </section>

          <aside className="order-summary">
            <span className="eyebrow">Resumen</span>
            <h2>Tu pedido</h2>
            <div className="summary-line">
              <span>Productos ({items.reduce((count, item) => count + item.quantity, 0)})</span>
              <strong>${total.toFixed(2)}</strong>
            </div>
            <div className="summary-line">
              <span>Envío</span>
              <strong className="summary-free">Gratis</strong>
            </div>
            <div className="summary-total">
              <span>Total</span>
              <strong>${total.toFixed(2)}</strong>
            </div>
            <button
              className="button button--primary button--checkout"
              type="button"
              onClick={() => window.alert("¡Gracias por tu interés! El pago estará disponible próximamente.")}
            >
              Proceder al pago
            </button>
            <Link className="summary-continue" to="/plants">Continuar comprando</Link>
          </aside>
        </div>
      )}
    </main>
  );
}
