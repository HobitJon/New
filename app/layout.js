import "./globals.css";
import AppNav from "../components/AppNav";

export const metadata = {
  title: "Foundation Suite — Problem Definition Prototype",
  description: "A simple thinking support tool for human decision making.",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <div className="shell">
          <header className="topbar">
            <p className="suite-label">Foundation Suite</p>
            <h2>Problem Definition System (Prototype)</h2>
            <p className="tagline">
              Clarify problems, break down complexity, and map decision terrain.
            </p>
          </header>
          <AppNav />
          <main className="main-content">{children}</main>
        </div>
      </body>
    </html>
  );
}
