import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Baluarte",
  description: "Plataforma de automatización legal para demandas ejecutivas",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="es">
      <body>{children}</body>
    </html>
  );
}
