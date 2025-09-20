import React, { useState, useEffect } from 'react';
import {
  Container,
  Typography,
  Button,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  Grid,
  Card,
  CardContent,
  CardActions,
  IconButton,
  Box,
  Alert,
  CircularProgress,
  Chip,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
} from '@mui/material';
import {
  Add,
  Edit,
  Delete,
  Inventory,
} from '@mui/icons-material';
import { Sweet, SweetCreate, SweetUpdate } from '../types';
import { sweetsAPI } from '../services/api';

const AdminPanel: React.FC = () => {
  const [sweets, setSweets] = useState<Sweet[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string>('');
  const [openDialog, setOpenDialog] = useState(false);
  const [editingSweet, setEditingSweet] = useState<Sweet | null>(null);
  const [formData, setFormData] = useState<SweetCreate>({
    name: '',
    category: '',
    price: 0,
    quantity: 0,
    description: '',
  });
  const [restockDialog, setRestockDialog] = useState(false);
  const [restockQuantity, setRestockQuantity] = useState(0);
  const [selectedSweet, setSelectedSweet] = useState<Sweet | null>(null);

  useEffect(() => {
    loadSweets();
  }, []);

  const loadSweets = async () => {
    try {
      setLoading(true);
      const data = await sweetsAPI.getAllSweets();
      setSweets(data);
    } catch (err: any) {
      setError('Failed to load sweets');
    } finally {
      setLoading(false);
    }
  };

  const handleOpenDialog = (sweet?: Sweet) => {
    if (sweet) {
      setEditingSweet(sweet);
      setFormData({
        name: sweet.name,
        category: sweet.category,
        price: sweet.price,
        quantity: sweet.quantity,
        description: sweet.description || '',
      });
    } else {
      setEditingSweet(null);
      setFormData({
        name: '',
        category: '',
        price: 0,
        quantity: 0,
        description: '',
      });
    }
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
    setEditingSweet(null);
    setFormData({
      name: '',
      category: '',
      price: 0,
      quantity: 0,
      description: '',
    });
  };

  const handleSubmit = async () => {
    try {
      if (editingSweet) {
        const updateData: SweetUpdate = {
          name: formData.name,
          category: formData.category,
          price: formData.price,
          quantity: formData.quantity,
          description: formData.description,
        };
        await sweetsAPI.updateSweet(editingSweet.id, updateData);
      } else {
        await sweetsAPI.createSweet(formData);
      }
      handleCloseDialog();
      loadSweets();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Operation failed');
    }
  };

  const handleDelete = async (sweetId: string) => {
    if (window.confirm('Are you sure you want to delete this sweet?')) {
      try {
        await sweetsAPI.deleteSweet(sweetId);
        loadSweets();
      } catch (err: any) {
        setError(err.response?.data?.detail || 'Delete failed');
      }
    }
  };

  const handleOpenRestock = (sweet: Sweet) => {
    setSelectedSweet(sweet);
    setRestockQuantity(0);
    setRestockDialog(true);
  };

  const handleRestock = async () => {
    if (selectedSweet && restockQuantity > 0) {
      try {
        await sweetsAPI.restockSweet(selectedSweet.id, restockQuantity);
        setRestockDialog(false);
        loadSweets();
      } catch (err: any) {
        setError(err.response?.data?.detail || 'Restock failed');
      }
    }
  };

  const categories = Array.from(new Set(sweets.map(sweet => sweet.category)));

  if (loading && sweets.length === 0) {
    return (
      <Container maxWidth="lg" sx={{ mt: 4 }}>
        <Box display="flex" justifyContent="center" alignItems="center" minHeight="50vh">
          <CircularProgress />
        </Box>
      </Container>
    );
  }

  return (
    <Container maxWidth="lg" sx={{ mt: 4 }}>
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4">
          Admin Panel
        </Typography>
        <Button
          variant="contained"
          startIcon={<Add />}
          onClick={() => handleOpenDialog()}
        >
          Add Sweet
        </Button>
      </Box>

      {error && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError('')}>
          {error}
        </Alert>
      )}

      <Grid container spacing={3}>
        {sweets.map((sweet) => (
          <Grid size={{ xs: 12, sm: 6, md: 4 }} key={sweet.id}>
            <Card sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
              <CardContent sx={{ flexGrow: 1 }}>
                <Typography variant="h6" component="h2" gutterBottom>
                  {sweet.name}
                </Typography>
                <Box sx={{ mb: 2 }}>
                  <Chip
                    label={sweet.category}
                    color="primary"
                    size="small"
                    sx={{ mr: 1 }}
                  />
                  <Chip
                    label={`$${sweet.price.toFixed(2)}`}
                    color="secondary"
                    size="small"
                  />
                </Box>
                {sweet.description && (
                  <Typography variant="body2" color="text.secondary" paragraph>
                    {sweet.description}
                  </Typography>
                )}
                <Typography variant="h6" color={sweet.quantity > 0 ? 'success.main' : 'error.main'}>
                  Stock: {sweet.quantity}
                </Typography>
              </CardContent>
              <CardActions>
                <IconButton
                  color="primary"
                  onClick={() => handleOpenDialog(sweet)}
                >
                  <Edit />
                </IconButton>
                <IconButton
                  color="secondary"
                  onClick={() => handleOpenRestock(sweet)}
                >
                  <Inventory />
                </IconButton>
                <IconButton
                  color="error"
                  onClick={() => handleDelete(sweet.id)}
                >
                  <Delete />
                </IconButton>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Add/Edit Dialog */}
      <Dialog open={openDialog} onClose={handleCloseDialog} maxWidth="sm" fullWidth>
        <DialogTitle>
          {editingSweet ? 'Edit Sweet' : 'Add New Sweet'}
        </DialogTitle>
        <DialogContent>
          <Grid container spacing={2} sx={{ mt: 1 }}>
            <Grid size={{ xs: 12 }}>
              <TextField
                fullWidth
                label="Name"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                required
              />
            </Grid>
            <Grid size={{ xs: 12, sm: 6 }}>
              <FormControl fullWidth required>
                <InputLabel>Category</InputLabel>
                <Select
                  value={formData.category}
                  onChange={(e) => setFormData({ ...formData, category: e.target.value })}
                  label="Category"
                >
                  {categories.map(category => (
                    <MenuItem key={category} value={category}>
                      {category}
                    </MenuItem>
                  ))}
                </Select>
              </FormControl>
            </Grid>
            <Grid size={{ xs: 12, sm: 6 }}>
              <TextField
                fullWidth
                label="Price"
                type="number"
                value={formData.price}
                onChange={(e) => setFormData({ ...formData, price: parseFloat(e.target.value) || 0 })}
                required
                inputProps={{ min: 0, step: 0.01 }}
              />
            </Grid>
            <Grid size={{ xs: 12, sm: 6 }}>
              <TextField
                fullWidth
                label="Quantity"
                type="number"
                value={formData.quantity}
                onChange={(e) => setFormData({ ...formData, quantity: parseInt(e.target.value) || 0 })}
                required
                inputProps={{ min: 0 }}
              />
            </Grid>
            <Grid size={{ xs: 12 }}>
              <TextField
                fullWidth
                label="Description"
                multiline
                rows={3}
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              />
            </Grid>
          </Grid>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseDialog}>Cancel</Button>
          <Button onClick={handleSubmit} variant="contained">
            {editingSweet ? 'Update' : 'Create'}
          </Button>
        </DialogActions>
      </Dialog>

      {/* Restock Dialog */}
      <Dialog open={restockDialog} onClose={() => setRestockDialog(false)}>
        <DialogTitle>Restock Sweet</DialogTitle>
        <DialogContent>
          <Typography variant="body1" gutterBottom>
            Restock: {selectedSweet?.name}
          </Typography>
          <TextField
            fullWidth
            label="Quantity to Add"
            type="number"
            value={restockQuantity}
            onChange={(e) => setRestockQuantity(parseInt(e.target.value) || 0)}
            inputProps={{ min: 1 }}
            sx={{ mt: 2 }}
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setRestockDialog(false)}>Cancel</Button>
          <Button onClick={handleRestock} variant="contained" disabled={restockQuantity <= 0}>
            Restock
          </Button>
        </DialogActions>
      </Dialog>
    </Container>
  );
};

export default AdminPanel;
