import { jwtDecode } from 'jwt-decode';

interface JwtPayload {
  user_id: number;
  exp: number;
  iat: number;
}

class ApiClient {
  private baseUrl: string = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';
  private token: string | null = null;

  constructor() {
    // Check for existing token in localStorage
    if (typeof window !== 'undefined') {
      this.token = localStorage.getItem('auth-token');

      // Check if token is expired
      if (this.token && this.isTokenExpired(this.token)) {
        this.clearToken();
      }
    }
  }

  private isTokenExpired(token: string): boolean {
    try {
      const decoded = jwtDecode<JwtPayload>(token);
      const currentTime = Date.now() / 1000;
      return decoded.exp < currentTime;
    } catch (error) {
      console.error('Error decoding token:', error);
      return true;
    }
  }

  setToken(token: string): void {
    this.token = token;
    if (typeof window !== 'undefined') {
      localStorage.setItem('auth-token', token);
    }
  }

  getToken(): string | null {
    // Check if token is expired before returning
    if (this.token && this.isTokenExpired(this.token)) {
      this.clearToken();
      return null;
    }
    return this.token;
  }

  clearToken(): void {
    this.token = null;
    if (typeof window !== 'undefined') {
      localStorage.removeItem('auth-token');
    }
  }

  async request(endpoint: string, options: RequestInit = {}): Promise<any> {
    const url = `${this.baseUrl}${endpoint}`;

    const headers = {
      'Content-Type': 'application/json',
      ...options.headers,
    };

    // Add authorization header if token exists
    const token = this.getToken();
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    const config: RequestInit = {
      ...options,
      headers,
    };

    try {
      const response = await fetch(url, config);

      // If we get a 401, clear the token and redirect to login
      if (response.status === 401) {
        this.clearToken();
        if (typeof window !== 'undefined') {
          window.location.href = '/login';
        }
        throw new Error('Unauthorized: Please log in again');
      }

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.message || `HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error(`API request failed: ${endpoint}`, error);
      throw error;
    }
  }

  // Specific API methods for tasks following the backend specification
  async getUserTasks(userId: number): Promise<any[]> {
    return this.get(`/api/v1/users/${userId}/todos`);
  }

  async createTask(userId: number, taskData: any): Promise<any> {
    return this.post(`/api/v1/users/${userId}/todos`, taskData);
  }

  async updateTask(userId: number, taskId: number, taskData: any): Promise<any> {
    return this.put(`/api/v1/users/${userId}/todos/${taskId}`, taskData);
  }

  async deleteTask(userId: number, taskId: number): Promise<any> {
    return this.delete(`/api/v1/users/${userId}/todos/${taskId}`);
  }

  async updateTaskStatus(userId: number, taskId: number, status: string): Promise<any> {
    return this.patch(`/api/v1/users/${userId}/todos/${taskId}/status`, { status });
  }

  // API method for getting user profile
  async getUserProfile(): Promise<any> {
    return this.get('/api/auth/me');
  }

  async get(endpoint: string): Promise<any> {
    return this.request(endpoint, { method: 'GET' });
  }

  async post(endpoint: string, data?: any): Promise<any> {
    return this.request(endpoint, {
      method: 'POST',
      body: data ? JSON.stringify(data) : undefined,
    });
  }

  async put(endpoint: string, data: any): Promise<any> {
    return this.request(endpoint, {
      method: 'PUT',
      body: JSON.stringify(data),
    });
  }

  async delete(endpoint: string): Promise<any> {
    return this.request(endpoint, { method: 'DELETE' });
  }

  async patch(endpoint: string, data: any): Promise<any> {
    return this.request(endpoint, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }
}

export const apiClient = new ApiClient();

// Export for use in components
export default ApiClient;