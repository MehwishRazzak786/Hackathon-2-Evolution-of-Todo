import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";
import { AuthProvider } from "@/context/AuthContext";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "Todo App",
  description: "Beautiful and secure todo application with authentication",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body
        className={`${geistSans.variable} ${geistMono.variable} antialiased`}
      >
        <AuthProvider>
          {/* Include a global script to handle auth redirects if needed */}
          <script
            dangerouslySetInnerHTML={{
              __html: `
                (function() {
                  // Global error handler to redirect to login on 401 errors
                  window.addEventListener('unhandledrejection', function(event) {
                    if (event.reason?.message?.includes('Unauthorized')) {
                      window.location.href = '/login';
                    }
                  });
                })();
              `,
            }}
          />
          {children}
        </AuthProvider>
      </body>
    </html>
  );
}
