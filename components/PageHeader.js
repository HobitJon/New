export default function PageHeader({ title, description }) {
  return (
    <section className="page-header">
      <h1>{title}</h1>
      <p>{description}</p>
      <p className="note">
        This tool supports your thinking. It does not make decisions for you.
      </p>
    </section>
  );
}
