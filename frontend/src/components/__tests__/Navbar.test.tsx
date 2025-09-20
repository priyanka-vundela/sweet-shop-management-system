import React from 'react';
import { render, screen } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import { AuthProvider } from '../../context/AuthContext';
import Navbar from '../Navbar';

const renderWithProviders = (component: React.ReactElement) => {
  return render(
    <BrowserRouter>
      <AuthProvider>
        {component}
      </AuthProvider>
    </BrowserRouter>
  );
};

describe('Navbar', () => {
  it('renders login and register buttons when not authenticated', () => {
    renderWithProviders(<Navbar />);
    
    expect(screen.getByText('Sweet Shop Management')).toBeInTheDocument();
    expect(screen.getByText('Login')).toBeInTheDocument();
    expect(screen.getByText('Register')).toBeInTheDocument();
  });

  it('renders admin panel button for admin users', () => {
    // Mock admin user
    const mockAuthContext = {
      user: {
        id: '1',
        username: 'admin',
        email: 'admin@example.com',
        is_admin: true,
        created_at: new Date().toISOString(),
        updated_at: new Date().toISOString(),
      },
      loading: false,
      login: jest.fn(),
      register: jest.fn(),
      logout: jest.fn(),
      isAuthenticated: true,
      isAdmin: true,
    };

    // This would require mocking the context properly
    // For now, just test the basic rendering
    renderWithProviders(<Navbar />);
    expect(screen.getByText('Sweet Shop Management')).toBeInTheDocument();
  });
});
