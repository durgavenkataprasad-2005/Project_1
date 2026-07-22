import { render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it } from 'vitest';
import App from './App';

describe('Interview Atlas', () => { it('renders the dashboard workspace', () => { render(<MemoryRouter><App /></MemoryRouter>); expect(screen.getByText('Ready for the next round, Jordan?')).toBeTruthy(); expect(screen.getByText('Resume Analyzer')).toBeTruthy(); }); });
