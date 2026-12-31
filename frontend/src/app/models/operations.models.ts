export interface State {
  id: number;
  name: string;
  description: string;
  color: string;
}

export interface Priority {
  id: number;
  name: string;
  description: string;
  color: string;
}

export interface Assignee {
  id: number;
  name: string;
  email: string;
  role: string;
}

export interface StateCreate {
  name: string;
  description: string;
  color: string;
}

export interface PriorityCreate {
  name: string;
  description: string;
  color: string;
}

export interface AssigneeCreate {
  name: string;
  email: string;
  role: string;
}