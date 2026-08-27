import { ENDPOINTS, GenieQueryRequest, GenieQueryResponse } from '../../../shared/endpoints';

const API_BASE_URL = process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000';

export class CampusApiClient {
  private static token: string | null = null;

  static setToken(token: string) {
    this.token = token;
  }

  private static async request<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      ...(options.headers as Record<string, string>),
    };

    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    }

    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
      ...options,
      headers,
    });

    if (!response.ok) {
      throw new Error(`API Error ${response.status}: ${response.statusText}`);
    }

    return response.json();
  }

  // 1. Databricks Genie Core Query
  static async queryGenie(payload: GenieQueryRequest): Promise<GenieQueryResponse> {
    return this.request<GenieQueryResponse>(ENDPOINTS.GENIE_QUERY, {
      method: 'POST',
      body: JSON.stringify(payload),
    });
  }

  // 2. Dean Dashboard
  static async getDeanLeaderboard() {
    return this.request(ENDPOINTS.DEAN_LEADERBOARD);
  }

  // 3. Students
  static async getStudentAttendance() {
    return this.request(ENDPOINTS.STUDENTS_ATTENDANCE);
  }

  // 4. Placement
  static async getPlacementReadiness() {
    return this.request(ENDPOINTS.PLACEMENT_READINESS_PREDICTOR);
  }

  // 5. Clubs
  static async getHiddenTalents() {
    return this.request(ENDPOINTS.CLUBS_HIDDEN_TALENT_RADAR);
  }
}
