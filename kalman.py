def kalman(F,true,G,R0):
  """
  F: forward operators
  true: x1, x2 .. xn  truth
  G: g1,g2 ... gn
  R: covaraince
  since prior covariance was 1
  and assuming our prior distrtib... wait i didnt read.. ignore what i just said
  """
  #R_prior = np.dot(F,np.dot(np.eye(2),F.T)) #since our prior cov is 1
  R_prior = np.dot(F,np.dot(np.array([[0.2**2,0.0],[0.0,0.5**2]]),F.T)) #since our prior cov is 1
  # since covariance is a matrix
  cov_shape = [len(true)]
  t_shape = [i for i in R_prior.shape] # this is a dumb way of doing this
  #cov_shape += (len(true))
  cov_shape += t_shape
  R_out = np.zeros(shape=cov_shape) #
  R_out[0] = R_prior
  mu_out = np.zeros(shape=(true.shape))
  mu_out[0] = true[0] # leave for now
  obs_out = np.zeros(shape=true.shape)
  #x_out = np.zeros(shape=(true.shape))
  #x_out[0] = true[0]
  # make sure it will actually work
  #assert (G.shape == true[0].shape), "guesses and variables must be the same length"
  ### start loop ###
  for ind in range(1,len(true)):
    #v_m1 = np.dot(G,true[ind]) + np.random.normal(0,0.2,size=(true[0].shape))
    v_m1 = np.dot(G,true[ind]) + np.random.multivariate_normal(np.zeros(2),np.eye(2)*0.2**2)
    ## priors
    #a_priori_u = np.dot(F,true[ind-1])# + np.random.multivariate_normal(np.zeros(2),np.eye(2)*0.2**2) # is ind coreect?
    a_priori_u = np.dot(F,mu_out[ind-1])# + np.random.multivariate_normal(np.zeros(2),np.eye(2)*0.2**2) # is ind coreect?
    a_priori_P = np.dot(F,np.dot(R_out[ind-1],F.T))# + np.random.multivariate_normal(np.zeros(2),np.eye(2)*0.2**2) # is ind coreect?
    #u_m1 = np.dot(F,x_out[ind-1])# + np.random.multivariate_normal(np.zeros(2),np.eye(2)*0.2**2) # is ind coreect?
    #x_out[ind] = u_m1
    #R_prior = np.dot(F,np.dot(np.eye(2),F.T)) #since our prior cov is 1
    #innovation = v_m1 - np.dot(G,u_m1)
    #innovation = v_m1 - np.dot(G,true[ind])
    innovation = v_m1 - np.dot(G,a_priori_u)
    #
    #residual_cov = np.dot(G,np.dot(R_out[ind-1],G.T))+R0 #moove R_prior to here?
    residual_cov = np.dot(G,np.dot(a_priori_P,G.T))+R0 #moove R_prior to here?
    # ^^^^^^^^^^^
    #print(type(residual_cov))
    if type(residual_cov) == np.float64:
      #K = np.dot(np.dot(R_out[ind-1],G.T),1/residual_cov)
      K = np.dot(np.dot(a_priori_P,G.T),1/residual_cov)
    else:
      #K = np.dot(np.dot(R_out[ind-1],G.T),np.linalg.inv(residual_cov))
      K = np.dot(np.dot(a_priori_P,G.T),np.linalg.inv(residual_cov))
    #mu_out[ind] = u_m1 + np.dot(K,innovation)
    #mu_out[ind] = a_priori_u + np.dot(K,innovation)
    mu_out[ind] = np.dot((np.eye(2) - np.dot(K,G)),a_priori_u)+ np.dot(K,innovation)
    #mu_out[ind] = true[ind] + np.dot(K,innovation)
    #R_out[ind] = np.dot((np.eye(N=len(true[0])) - np.dot(K,G)),R_out[ind-1])
    R_out[ind] = np.dot((np.eye(2) - np.dot(K,G)),a_priori_P)
    obs_out[ind] = v_m1
  return R_out,mu_out,obs_out
