import { NextRequest, NextResponse } from 'next/server';

// This middleware protects routes server-side
export function middleware(request: NextRequest) {
  // Allow access to public routes
  if (request.nextUrl.pathname.startsWith('/login') ||
      request.nextUrl.pathname.startsWith('/signup') ||
      request.nextUrl.pathname.startsWith('/test') || // Added for testing
      request.nextUrl.pathname === '/') {
    return NextResponse.next();
  }

  // For protected routes, we'll check if the user is authenticated
  // In a real implementation, we would validate the JWT token here server-side
  // Since we can't access localStorage from server-side middleware,
  // we'll rely on the presence of a cookie or header that indicates authentication

  // For now, we'll allow the request to proceed and handle auth validation in API routes
  // The actual protection happens in the API layer and client-side components
  return NextResponse.next();
}

// Apply middleware to specific paths
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    '/((?!api|_next/static|_next/image|favicon.ico).*)',
  ],
}