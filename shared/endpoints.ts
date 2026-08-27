/**
 * Central API Endpoints Registry & Types for TypeScript Frontend.
 * All frontend API calls MUST use these constants and types.
 */

export enum UserRole {
  STUDENT = 'STUDENT',
  EDUCATOR = 'EDUCATOR',
  DEAN = 'DEAN',
  HOD = 'HOD',
  PLACEMENT_OFFICER = 'PLACEMENT_OFFICER',
  ADMIN_OFFICER = 'ADMIN_OFFICER',
  OPERATIONS_HEAD = 'OPERATIONS_HEAD',
  RESEARCHER = 'RESEARCHER',
  CLUB_LEAD = 'CLUB_LEAD',
}

export const ENDPOINTS = {
  // Auth & Databricks Genie Core
  AUTH_LOGIN: '/api/v1/auth/login',
  AUTH_ME: '/api/v1/auth/me',
  GENIE_QUERY: '/api/v1/genie/query',
  GENIE_HISTORY: '/api/v1/genie/history',

  // Dean Dashboard
  DEAN_CALENDAR_EVENTS: '/api/v1/dean/calendar-events',
  DEAN_LEADERBOARD: '/api/v1/dean/leaderboard',
  DEAN_PLACEMENT_ANALYSIS: '/api/v1/dean/placement-analysis',
  DEAN_CAMPUS_INTELLIGENCE: '/api/v1/dean/campus-intelligence',
  DEAN_WHAT_IF_SIMULATOR: '/api/v1/dean/what-if-simulator',
  DEAN_HIDDEN_PROBLEMS: '/api/v1/dean/hidden-problems',
  DEAN_BUDGET_OPTIMIZER: '/api/v1/dean/budget-optimizer',
  DEAN_OPPORTUNITY_EQUITY: '/api/v1/dean/opportunity-equity',

  // Students & Educators
  STUDENTS_ATTENDANCE: '/api/v1/students/attendance',
  STUDENTS_ANNOUNCEMENTS: '/api/v1/students/announcements',
  STUDENTS_FEES: '/api/v1/students/fees',
  STUDENTS_ASSIGNMENTS: '/api/v1/students/assignments',
  STUDENTS_RESULTS: '/api/v1/students/results',

  EDUCATORS_WORKLOAD: '/api/v1/educators/workload',
  EDUCATORS_TIMETABLE: '/api/v1/educators/timetable',
  EDUCATORS_COLLABORATION_FINDER: '/api/v1/educators/collaboration-finder',
  EDUCATORS_ASSESSMENTS: '/api/v1/educators/assessments',

  // Placement & Admin
  PLACEMENT_STUDENT_PERFORMANCE: '/api/v1/placement/student-performance',
  PLACEMENT_PARTNERED_COMPANIES: '/api/v1/placement/partnered-companies',
  PLACEMENT_CALENDAR: '/api/v1/placement/calendar',
  PLACEMENT_READINESS_PREDICTOR: '/api/v1/placement/readiness-predictor',
  PLACEMENT_INTERVENTION_OPTIMIZER: '/api/v1/placement/intervention-optimizer',
  PLACEMENT_RECRUITER_DEMAND_RADAR: '/api/v1/placement/recruiter-demand-radar',

  ADMIN_FEES_MANAGEMENT: '/api/v1/admin/fees-management',
  ADMIN_ADMISSIONS: '/api/v1/admin/admissions',
  ADMIN_BANK_STATEMENTS: '/api/v1/admin/bank-statements',
  ADMIN_TRANSPORT_ALLOCATION: '/api/v1/admin/transport-allocation',

  // Clubs & Researchers
  CLUBS_HIDDEN_TALENT_RADAR: '/api/v1/clubs/hidden-talent-radar',
  CLUBS_COLLABORATION_GENIE: '/api/v1/clubs/collaboration-genie',
  CLUBS_EVENT_SUCCESS_PREDICTOR: '/api/v1/clubs/event-success-predictor',
  CLUBS_SMART_EVENT_TIMING: '/api/v1/clubs/smart-event-timing',
  CLUBS_FUTURE_LEADER_FINDER: '/api/v1/clubs/future-leader-finder',

  RESEARCHERS_COLLISION_DETECTOR: '/api/v1/researchers/collision-detector',
  RESEARCHERS_TEAM_BUILDER: '/api/v1/researchers/team-builder',
  RESEARCHERS_OPPORTUNITY_RADAR: '/api/v1/researchers/opportunity-radar',
  RESEARCHERS_UNUSED_ASSET_FINDER: '/api/v1/researchers/unused-asset-finder',

  // Operations Head
  OPERATIONS_DEMAND_PREDICTION: '/api/v1/operations/demand-prediction',
  OPERATIONS_RESOURCE_UTILIZATION: '/api/v1/operations/resource-utilization',
  OPERATIONS_FACILITY_WHAT_IF: '/api/v1/operations/facility-what-if',
  OPERATIONS_MAINTENANCE_RADAR: '/api/v1/operations/maintenance-radar',
  OPERATIONS_CAMPUS_FLOW: '/api/v1/operations/campus-flow',
} as const;

export interface GenieQueryRequest {
  prompt: string;
  context_domain?: string;
  filters?: Record<string, any>;
}

export interface GenieQueryResponse {
  status: 'success' | 'error';
  query_id: string;
  natural_answer: string;
  sql_generated?: string;
  structured_data: Record<string, any>[];
  visualization_suggestion?: 'BAR_CHART' | 'LINE_CHART' | 'PIE_CHART' | 'TABLE' | 'KPI_CARD';
}

export interface UserProfile {
  id: string;
  name: string;
  email: string;
  role: UserRole;
  department?: string;
}
