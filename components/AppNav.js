"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

const navItems = [
  { href: "/", label: "1. Problem Definition" },
  { href: "/decomposition-plan", label: "2. Decomposition Plan" },
  { href: "/decision-terrain", label: "3. Decision Terrain" },
  { href: "/memory-log", label: "4. Memory Log" },
];

export default function AppNav() {
  const pathname = usePathname();

  return (
    <nav className="nav">
      {navItems.map((item) => {
        const isActive = pathname === item.href;

        return (
          <Link
            key={item.href}
            href={item.href}
            className={`nav-link ${isActive ? "active" : ""}`}
          >
            {item.label}
          </Link>
        );
      })}
    </nav>
  );
}
