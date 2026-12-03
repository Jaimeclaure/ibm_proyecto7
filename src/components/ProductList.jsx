import { useDispatch, useSelector } from "react-redux";
import { addToCart, selectCartItems } from "../redux/CartSlice.jsx";

const categories = [
  {
    id: "easy-care",
    title: "Fáciles de cuidar",
    description: "Verde sin complicaciones para empezar.",
    plants: [
      { id: "monstera", name: "Monstera deliciosa", price: 28, image: "photo-1614594975525-e45190c55d0b" },
      { id: "snake-plant", name: "Lengua de suegra", price: 22, image: "photo-1593691509543-c55fb32e5cee" },
      { id: "zz-plant", name: "Zamioculca", price: 26, image: "photo-1501004318641-b39e6451bec6" },
      { id: "pothos", name: "Poto dorado", price: 18, image: "photo-1497250681960-ef046c08a56e" },
      { id: "rubber-plant", name: "Árbol del caucho", price: 32, image: "photo-1509423350716-97f9360b4e09" },
      { id: "jade-plant", name: "Árbol de jade", price: 20, image: "photo-1509423350716-97f9360b4e09" },
    ],
  },
  {
    id: "low-light",
    title: "Para poca luz",
    description: "Encuentra el rincón ideal para cada una.",
    plants: [
      { id: "peace-lily", name: "Lirio de la paz", price: 24, image: "photo-1597055181300-d5f8c3d84a9f" },
      { id: "calathea", name: "Calathea orbifolia", price: 34, image: "photo-1593691509543-c55fb32e5cee" },
      { id: "parlor-palm", name: "Palma de salón", price: 27, image: "photo-1518531933037-91b2f5f229cc" },
      { id: "chinese-evergreen", name: "Aglaonema", price: 29, image: "photo-1597055181300-d5f8c3d84a9f" },
      { id: "bird-nest-fern", name: "Nido de ave", price: 23, image: "photo-1509423350716-97f9360b4e09" },
      { id: "heartleaf-philodendron", name: "Filodendro corazón", price: 21, image: "photo-1497250681960-ef046c08a56e" },
    ],
  },
  {
    id: "pet-friendly",
    title: "Amigables con mascotas",
    description: "Belleza natural pensada para compartir.",
    plants: [
      { id: "spider-plant", name: "Cinta o malamadre", price: 19, image: "photo-1501004318641-b39e6451bec6" },
      { id: "boston-fern", name: "Helecho de Boston", price: 25, image: "photo-1518531933037-91b2f5f229cc" },
      { id: "parlor-palm-pet", name: "Palma kentia", price: 27, image: "photo-1518531933037-91b2f5f229cc" },
      { id: "baby-rubber-plant", name: "Peperomia obtusifolia", price: 23, image: "photo-1497250681960-ef046c08a56e" },
      { id: "african-violet", name: "Violeta africana", price: 17, image: "photo-1459156212016-c812468e2115" },
      { id: "haworthia", name: "Haworthia", price: 16, image: "photo-1509423350716-97f9360b4e09" },
    ],
  },
];

function plantImage(image) {
  return `https://images.unsplash.com/${image}?auto=format&fit=crop&w=720&q=80`;
}

export default function ProductList() {
  const dispatch = useDispatch();
  const cartItems = useSelector(selectCartItems);
  const cartIds = new Set(cartItems.map((item) => item.id));

  return (
    <main className="catalog section-wrap">
      <div className="page-heading">
        <div>
          <span className="eyebrow">Nuestra colección</span>
          <h1>Encuentra tu próxima planta</h1>
        </div>
        <p>Pequeños toques de verde. Grandes cambios en cómo se siente tu hogar.</p>
      </div>

      {categories.map((category) => (
        <section className="category" key={category.id} aria-labelledby={`${category.id}-title`}>
          <div className="category__heading">
            <div>
              <h2 id={`${category.id}-title`}>{category.title}</h2>
              <p>{category.description}</p>
            </div>
            <span className="category__count">0{category.plants.length} plantas</span>
          </div>
          <div className="product-grid">
            {category.plants.map((plant) => {
              const added = cartIds.has(plant.id);
              return (
                <article className="product-card" key={plant.id}>
                  <div className="product-card__image-wrap">
                    <img
                      className="product-card__image"
                      src={plantImage(plant.image)}
                      alt={plant.name}
                      loading="lazy"
                    />
                    <span className="product-card__badge">Planta de interior</span>
                  </div>
                  <div className="product-card__details">
                    <h3>{plant.name}</h3>
                    <div className="product-card__purchase">
                      <span className="price">${plant.price.toFixed(2)}</span>
                      <button
                        className={added ? "button button--added" : "button button--primary"}
                        type="button"
                        disabled={added}
                        onClick={() => dispatch(addToCart(plant))}
                      >
                        {added ? "Agregada ✓" : "Agregar al carrito"}
                      </button>
                    </div>
                  </div>
                </article>
              );
            })}
          </div>
        </section>
      ))}
    </main>
  );
}
