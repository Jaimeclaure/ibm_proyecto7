export default function AboutUs() {
  return (
    <section className="about section-wrap" aria-labelledby="about-title">
      <div className="about__intro">
        <span className="eyebrow">Nuestra historia</span>
        <h2 id="about-title">Creemos en el poder de lo natural.</h2>
      </div>
      <div className="about__copy">
        <p>
          Paradise Nursery nació de una idea sencilla: todos merecemos un
          espacio que nos ayude a sentirnos bien. Seleccionamos plantas
          especiales y fáciles de cuidar para acompañarte en cada etapa.
        </p>
        <p>
          Desde nuestro vivero hasta tu hogar, cada planta se prepara con
          atención y cariño. Te ayudamos a encontrar la compañera verde ideal,
          tanto si es tu primera planta como si ya tienes una pequeña jungla.
        </p>
        <div className="about__values">
          <span><strong>01</strong> Plantas seleccionadas</span>
          <span><strong>02</strong> Consejos para cuidarlas</span>
          <span><strong>03</strong> Naturaleza para cada espacio</span>
        </div>
      </div>
    </section>
  );
}
